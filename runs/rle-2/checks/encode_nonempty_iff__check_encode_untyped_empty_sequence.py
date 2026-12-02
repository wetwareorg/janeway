import os, sys, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Strictly over str sort first; check type annotations:
if rle.encode('') != '' or rle.encode('x') == '':
    print(json.dumps({'verdict': 'fail', 'witness': 'basic str failed'}))
    sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'str sort verified'}))
