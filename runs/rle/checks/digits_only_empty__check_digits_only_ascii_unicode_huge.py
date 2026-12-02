import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
cases = ['', '0', '1', '1234567890', '²³¹', '٠١٢٣', '9' * 10000]
failed = None
for c in cases:
    assert all(ch.isdigit() for ch in c)
    try:
        res = rle.decode(c)
        if res != '':
            failed = {'input_sample': c[:20], 'got': res[:20]}
            break
    except Exception as e:
        failed = {'input_sample': c[:20], 'error': repr(e)}
        break
if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases)}}))
