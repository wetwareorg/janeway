import importlib.util, json, os, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

def cli(mode, text):
    p = subprocess.run([sys.executable, rle_path, mode], input=text, text=True, capture_output=True, check=True)
    return p.stdout

got_enc = rle.encode('')
got_dec = rle.decode('')
got_cli_enc = cli('encode', '')
got_cli_dec = cli('decode', '')
if any(x != '' for x in (got_enc, got_dec, got_cli_enc, got_cli_dec)):
    print(json.dumps({'verdict': 'fail', 'witness': [got_enc, got_dec, got_cli_enc, got_cli_dec]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 4}))
