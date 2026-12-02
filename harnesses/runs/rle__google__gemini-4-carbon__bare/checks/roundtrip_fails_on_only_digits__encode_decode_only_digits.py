import os, sys, json, random, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

all_digits = [chr(cp) for cp in range(0x110000) if chr(cp).isdigit()]
tests = ['0', '9' * 1000, '²³¹', ''.join(all_digits)]
rng = random.Random(99)
for _ in range(300):
    tests.append(''.join(rng.choice(all_digits) for _ in range(rng.randint(1, 50))))

for s in tests:
    enc = rle.encode(s)
    dec = rle.decode(enc)
    if dec != '':
        print(json.dumps({'verdict': 'fail', 'witness': {'s': [ord(c) for c in s[:10]], 'enc': enc[:20], 'dec': dec[:20]}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(tests)}}))
