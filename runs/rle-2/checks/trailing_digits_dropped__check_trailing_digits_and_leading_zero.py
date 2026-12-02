import os, sys, subprocess, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
d1 = rle.decode('1a2')
d2 = rle.decode('01a')
d3 = rle.decode('1a')
if d1 != 'a' or d2 != d3:
    print(json.dumps({'verdict': 'fail', 'witness': {'d1': d1, 'd2': d2, 'd3': d3}}))
    sys.exit(0)
p1 = subprocess.run([sys.executable, src_path, 'decode'], input='1a2', text=True, capture_output=True)
p2 = subprocess.run([sys.executable, src_path, 'decode'], input='01a', text=True, capture_output=True)
p3 = subprocess.run([sys.executable, src_path, 'decode'], input='1a', text=True, capture_output=True)
if p1.returncode != 0 or p2.returncode != 0 or p3.returncode != 0 or p1.stdout != 'a' or p2.stdout != p3.stdout:
    print(json.dumps({'verdict': 'fail', 'witness': {'p1': p1.stdout, 'p2': p2.stdout, 'p3': p3.stdout}}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': {'d1': d1, 'd2': d2}}))
