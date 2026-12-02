import os, sys, json, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

try:
    enc = rle.encode('')
    dec = rle.decode('')
    if enc == '' and dec == '':
        print(json.dumps({'verdict': 'pass', 'witness': {'encode': enc, 'decode': dec}}))
    else:
        print(json.dumps({'verdict': 'fail', 'witness': {'encode': enc, 'decode': dec}}))
except Exception as e:
    print(json.dumps({'verdict': 'fail', 'witness': repr(e)}))
