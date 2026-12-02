import os, sys, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

got = rle.encode('a' * 10)
if got != '10a':
    print(json.dumps({'verdict': 'fail', 'witness': got}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': got}))
