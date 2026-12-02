import os, sys, json, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

cases = [
    '²a',
    '³!',
    '①z',
    '²2a',
    '²²²b',
    '⁹0x',
    '²a²b',
    '₀_',
]

for s in cases:
    enc = rle.encode(s)
    try:
        res = rle.decode(enc)
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': enc, 'decoded': res}}))
        sys.exit(0)
    except ValueError:
        pass

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(cases)}}))
