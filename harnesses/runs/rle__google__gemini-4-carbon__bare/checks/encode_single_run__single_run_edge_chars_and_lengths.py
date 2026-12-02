import os, sys, json, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

chars = ['a', '0', '9', '\x00', '\n', '\r', '²', '\ud800', '🎉', '{', '}']
lengths = [1, 2, 9, 10, 11, 99, 100, 1024]

for c in chars:
    for k in lengths:
        s = c * k
        expected = f'{k}{c}'
        try:
            got = rle.encode(s)
            if got != expected:
                print(json.dumps({'verdict': 'fail', 'witness': {'char_ord': ord(c), 'k': k, 'got': got}}))
                sys.exit(0)
        except Exception as e:
            print(json.dumps({'verdict': 'fail', 'witness': {'char_ord': ord(c), 'k': k, 'error': repr(e)}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'chars': len(chars), 'lengths': lengths}}))
