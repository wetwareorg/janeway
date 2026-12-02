import os, sys, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
lhs = rle.encode('a' + 'a')
rhs = rle.encode('a') + rle.encode('a')
if lhs == rhs:
    print(json.dumps({'verdict': 'fail', 'witness': {'lhs': lhs, 'rhs': rhs}}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': {'lhs': lhs, 'rhs': rhs}}))
