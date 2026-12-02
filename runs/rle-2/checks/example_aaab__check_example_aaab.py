import os, sys, subprocess, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
e = rle.encode('aaab')
d = rle.decode('3a1b')
if e != '3a1b' or d != 'aaab':
    print(json.dumps({'verdict': 'fail', 'witness': {'encode': e, 'decode': d}}))
    sys.exit(0)
p1 = subprocess.run([sys.executable, src_path, 'encode'], input='aaab', text=True, capture_output=True)
p2 = subprocess.run([sys.executable, src_path, 'decode'], input='3a1b', text=True, capture_output=True)
if p1.returncode != 0 or p1.stdout != '3a1b' or p2.returncode != 0 or p2.stdout != 'aaab':
    print(json.dumps({'verdict': 'fail', 'witness': {'cli_e': p1.stdout, 'cli_d': p2.stdout}}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': {'e': e, 'd': d}}))
