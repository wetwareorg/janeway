import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
pool = ['a', 'b', ' ', '+', '-', '\n', '\x00', '½', 'Ⅳ', '😀']
pairs = [(x, y) for x in pool[:6] for y in pool[:6]]
for _ in range(250):
    c1 = chr(rng.randint(0, 0xFFFF))
    c2 = chr(rng.randint(0, 0xFFFF))
    if not (0xD800 <= ord(c1) <= 0xDFFF or 0xD800 <= ord(c2) <= 0xDFFF or c1.isdigit() or c2.isdigit()):
        pairs.append((c1, c2))

for c1, c2 in pairs:
    for inp in (c1 + c2, '2' + c1 + c2):
        try:
            res = rle.decode(inp)
            print(json.dumps({'verdict': 'fail', 'witness': [inp, res]}))
            sys.exit(0)
        except ValueError:
            pass

p = subprocess.run([sys.executable, rle_path, 'decode'], input='ab', text=True, capture_output=True)
if p.returncode == 0 or 'ValueError' not in p.stderr:
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p.returncode, p.stderr]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(pairs) * 2 + 1}))
