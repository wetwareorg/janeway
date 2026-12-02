import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
res = rle.encode('')
if res != '' or type(res) is not str:
    print(json.dumps({'verdict': 'fail', 'witness': repr(res)}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': repr(res)}))
