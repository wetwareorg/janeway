import os, sys, random, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
rng = random.Random(42)
cases = ['a', '0', ' ', '\n', '\x00', 'é', '🚀', '1', 'aa', 'ab']
for _ in range(200):
    ln = rng.randint(1, 50)
    cases.append(''.join(chr(rng.randint(0, 0x2ff)) for _ in range(ln)))
for s in cases:
    out = rle.encode(s)
    if out == '':
        print(json.dumps({'verdict': 'fail', 'witness': s}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
