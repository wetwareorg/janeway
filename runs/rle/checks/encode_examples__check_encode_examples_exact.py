import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
r1 = rle.encode('aaab')
r2 = rle.encode('aabba')
if r1 != '3a1b' or r2 != '2a2b1a':
    print(json.dumps({'verdict': 'fail', 'witness': {'aaab': r1, 'aabba': r2}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'aaab': r1, 'aabba': r2}}))
