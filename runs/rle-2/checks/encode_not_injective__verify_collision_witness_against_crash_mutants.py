import os, sys, json, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

pairs = [
    ('1' * 111 + 'a', '1' + 'a' * 111),
    ('1' * 12 + 'b', '2' + 'b' * 112),
    ('2' * 21 + 'a', '1' * 2 + 'a' * 12),
]

found = None
for x0, x1 in pairs:
    if x0 != x1:
        e0 = rle.encode(x0)
        e1 = rle.encode(x1)
        if e0 == e1:
            found = {'e': e0, 'len0': len(x0), 'len1': len(x1)}
            break

if found is None:
    print(json.dumps({'verdict': 'fail', 'witness': 'none of the candidate collision pairs collided'}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': found}))
