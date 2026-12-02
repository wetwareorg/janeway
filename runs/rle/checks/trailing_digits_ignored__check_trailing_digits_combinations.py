import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
x0_list = ['', '3a', '3a1b', '0z', '2a99', '1a²³', '5000' + 'x' * 0]
x0_list = [x for x in x0_list]
x1_list = ['', '0', '123', '²³', '٠١', '8' * 6000]
failed = None
for x0 in x0_list:
    base = rle.decode(x0)
    for x1 in x1_list:
        assert all(ch.isdigit() for ch in x1)
        try:
            got = rle.decode(x0 + x1)
            if got != base:
                failed = {'x0': x0, 'x1': x1[:20], 'base': base, 'got': got}
                break
        except Exception as e:
            failed = {'x0': x0, 'x1': x1[:20], 'error': repr(e)}
            break
    if failed:
        break
if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'x0_count': len(x0_list), 'x1_count': len(x1_list)}}))
