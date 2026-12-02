import importlib.util, json, os, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

def cli(mode, text):
    p = subprocess.run([sys.executable, rle_path, mode], input=text, text=True, capture_output=True, check=True)
    return p.stdout

cases = [
    ('encode', 'aaab', rle.encode('aaab'), '3a1b'),
    ('encode', 'a', rle.encode('a'), '1a'),
    ('decode', '3a1b', rle.decode('3a1b'), 'aaab'),
    ('cli_enc', 'aaab', cli('encode', 'aaab'), '3a1b'),
    ('cli_dec', '3a1b', cli('decode', '3a1b'), 'aaab'),
]
for tag, inp, got, exp in cases:
    if got != exp:
        print(json.dumps({'verdict': 'fail', 'witness': [tag, inp, got, exp]}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
