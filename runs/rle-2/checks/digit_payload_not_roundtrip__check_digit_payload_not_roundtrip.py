import importlib.util, json, os, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

digits = [chr(cp) for cp in range(0x110000) if not (0xD800 <= cp <= 0xDFFF) and chr(cp).isdigit()]
for c in digits:
    enc = rle.encode(c)
    dec = rle.decode(enc)
    if dec != '':
        print(json.dumps({'verdict': 'fail', 'witness': [c, enc, dec]}))
        sys.exit(0)

p1 = subprocess.run([sys.executable, rle_path, 'encode'], input='5', text=True, capture_output=True, check=True)
p2 = subprocess.run([sys.executable, rle_path, 'decode'], input=p1.stdout, text=True, capture_output=True, check=True)
if p1.stdout != '15' or p2.stdout != '':
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p1.stdout, p2.stdout]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(digits)}))
