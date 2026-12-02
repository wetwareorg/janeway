import os, sys, json, random, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

candidates = ['', 'a', ' ', '\t', '\n', '\r', '\x00', '0', '1', '😊', '🏳️‍🌈', 'aa', 'ab']
rng = random.Random(42)
for _ in range(200):
    ln = rng.randint(1, 20)
    s = ''.join(chr(rng.randint(0, 1000)) for _ in range(ln))
    candidates.append(s)

for s in candidates:
    enc = rle.encode(s)
    if (enc == '') != (s == ''):
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': enc}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(candidates)}))
