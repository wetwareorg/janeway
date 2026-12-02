import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
r0 = rle.decode('0a')
r01 = rle.decode('01a')
r10 = rle.decode('10a')
if r0 != '' or r01 != 'a' or r10 != 'aaaaaaaaaa':
    print(json.dumps({'verdict': 'fail', 'witness': {'0a': r0, '01a': r01, '10a': r10}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'0a': r0, '01a': r01, '10a': r10}}))
