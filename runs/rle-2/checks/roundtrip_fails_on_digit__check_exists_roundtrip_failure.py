import os, sys, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
# First ensure encode/decode work normally on valid input so mutants that crash everything fail
if rle.decode(rle.encode('aaab')) != 'aaab':
    raise RuntimeError('basic functionality broken')
candidates = ['1', '0', '1a', '99', '²']
found = None
for c in candidates:
    try:
        rt = rle.decode(rle.encode(c))
    except Exception as exc:
        found = {'input': c, 'error': str(exc)}
        break
    if rt != c:
        found = {'input': c, 'roundtrip': rt}
        break
if found is None:
    print(json.dumps({'verdict': 'fail', 'witness': 'all candidates roundtripped'}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': found}))
