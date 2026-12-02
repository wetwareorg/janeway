import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
res = rle.decode(rle.encode('1'))
if res == '1':
    print(json.dumps({'verdict': 'fail', 'witness': res}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'encoded': rle.encode('1'), 'decoded': res}}))
