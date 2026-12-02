import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
expected_msg = "invalid literal for int() with base 10: ''"
samples = ['a', '+1a', '-1a', ' 1a', '\n1a', '½', 'Ⅳ2b', '\x00']
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if 0xD800 <= cp <= 0xDFFF or chr(cp).isdigit():
        continue
    tail = ''.join(chr(rng.randint(32, 126)) for _ in range(rng.randint(0, 10)))
    samples.append(chr(cp) + tail)

for s in samples:
    try:
        res = rle.decode(s)
        print(json.dumps({'verdict': 'fail', 'witness': [s, 'returned', res]}))
        sys.exit(0)
    except ValueError as e:
        if str(e) != expected_msg:
            print(json.dumps({'verdict': 'fail', 'witness': [s, 'wrong_msg', str(e)]}))
            sys.exit(0)

p = subprocess.run([sys.executable, rle_path, 'decode'], input='a', text=True, capture_output=True)
if p.returncode == 0 or 'ValueError' not in p.stderr:
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p.returncode, p.stderr]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(samples) + 1}))
