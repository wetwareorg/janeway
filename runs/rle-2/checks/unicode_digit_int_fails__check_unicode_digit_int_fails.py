import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
chars = ['a', '\x00', '\n', '+', '-', '½', 'Ⅳ', '😀']
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if 0xD800 <= cp <= 0xDFFF:
        continue
    c = chr(cp)
    if not c.isdigit():
        chars.append(c)

for c in chars:
    s = '²' + c
    try:
        res = rle.decode(s)
        print(json.dumps({'verdict': 'fail', 'witness': [s, res]}))
        sys.exit(0)
    except ValueError:
        pass

p = subprocess.run([sys.executable, rle_path, 'decode'], input='²a', text=True, capture_output=True)
if p.returncode == 0 or 'ValueError' not in p.stderr:
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p.returncode, p.stderr]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(chars) + 1}))
