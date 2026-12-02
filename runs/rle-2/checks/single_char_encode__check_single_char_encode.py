import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
chars = ['', 'a', '0', '9', '\x00', '\n', '²', '٣', '😀']
chars = [c for c in chars if len(c) == 1]
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if 0xD800 <= cp <= 0xDFFF:
        continue
    chars.append(chr(cp))

for c in chars:
    got = rle.encode(c)
    if got != '1' + c:
        print(json.dumps({'verdict': 'fail', 'witness': [c, got]}))
        sys.exit(0)
p = subprocess.run([sys.executable, rle_path, 'encode'], input='x', text=True, capture_output=True, check=True)
if p.stdout != '1x':
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p.stdout]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(chars) + 1}))
