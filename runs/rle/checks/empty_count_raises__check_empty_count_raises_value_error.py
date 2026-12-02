import os, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
cases = ['a', '1ab', '-1a', '+1a', ' ', '\n']
failed = None
for c in cases:
    try:
        res = rle.decode(c)
        failed = {'input': c, 'returned': res}
        break
    except ValueError:
        pass
    except Exception as e:
        failed = {'input': c, 'wrong_exception': repr(e)}
        break
if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': cases}))
