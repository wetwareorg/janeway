import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
chars = ['a', '0', '9', '\x00', '\n', '\r', ' ', '²', '😀', '\uffff']
counts = [1, 2, 9, 10, 11, 99, 100, 10000]
failed = None
for c in chars:
    for n in counts:
        s = c * n
        expected = f'{n}{c}'
        got = rle.encode(s)
        if got != expected:
            failed = {'char': c, 'n': n, 'got': got[:50]}
            break
    if failed:
        break
if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'tested_chars': len(chars), 'tested_counts': counts}}))
