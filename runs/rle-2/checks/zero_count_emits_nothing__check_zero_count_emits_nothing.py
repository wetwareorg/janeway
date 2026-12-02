import os, sys, subprocess, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

got = rle.decode('0a')
if got != '':
    print(json.dumps({'verdict': 'fail', 'witness': got}))
    sys.exit(0)

proc = subprocess.run([sys.executable, src, 'decode'], input='0a', text=True, capture_output=True, check=True)
if proc.stdout != '':
    print(json.dumps({'verdict': 'fail', 'witness': proc.stdout}))
    sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': got}))
