import os, sys, subprocess, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
res = rle.encode('')
if res != '':
    print(json.dumps({'verdict': 'fail', 'witness': {'direct': res}}))
    sys.exit(0)
proc = subprocess.run([sys.executable, src_path, 'encode'], input='', text=True, capture_output=True)
if proc.returncode != 0 or proc.stdout != '':
    print(json.dumps({'verdict': 'fail', 'witness': {'cli_rc': proc.returncode, 'cli_out': proc.stdout}}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'encode("") == ""'}))
