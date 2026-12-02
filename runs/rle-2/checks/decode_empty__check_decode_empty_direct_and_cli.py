import os, sys, subprocess, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

res = rle.decode('')
if res != '':
    print(json.dumps({'verdict': 'fail', 'witness': {'direct': res}}))
    sys.exit(0)

proc = subprocess.run([sys.executable, src, 'decode'], input='', text=True, capture_output=True, check=True)
if proc.stdout != '':
    print(json.dumps({'verdict': 'fail', 'witness': {'cli': proc.stdout}}))
    sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': ''}))
