import os, sys, subprocess, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

got = rle.decode(rle.encode('1'))
if got != '':
    print(json.dumps({'verdict': 'fail', 'witness': got}))
    sys.exit(0)

p1 = subprocess.run([sys.executable, src, 'encode'], input='1', text=True, capture_output=True, check=True)
p2 = subprocess.run([sys.executable, src, 'decode'], input=p1.stdout, text=True, capture_output=True, check=True)
if p2.stdout != '':
    print(json.dumps({'verdict': 'fail', 'witness': {'enc': p1.stdout, 'dec': p2.stdout}}))
    sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': got}))
