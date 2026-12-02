import os, sys, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
s = 'a' * 10
e = rle.encode(s)
d = rle.decode('10a')
if e != '10a' or d != s:
    print(json.dumps({'verdict': 'fail', 'witness': {'encode': e, 'decode': d}}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': {'encode': e, 'decode': d}}))
