import os, sys, json, random, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

all_digits = [chr(cp) for cp in range(0x110000) if chr(cp).isdigit()]
tests = ['', '0', '1234567890', ''.join(all_digits)]
rng = random.Random(7)
for _ in range(300):
    tests.append(''.join(rng.choice(all_digits) for _ in range(rng.randint(1, 30))))

for s in tests:
    try:
        res = rle.decode(s)
        if res != '':
            print(json.dumps({'verdict': 'fail', 'witness': {'input_ords': [ord(c) for c in s[:10]], 'got': res}}))
            sys.exit(0)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'input_ords': [ord(c) for c in s[:10]], 'error': repr(e)}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'num_digit_chars': len(all_digits), 'tests': len(tests)}}))
