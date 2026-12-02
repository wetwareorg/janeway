import os, sys, json, importlib.util, itertools

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Check long runs (>9, >99) without digits
for n in [0, 1, 2, 9, 10, 11, 99, 100, 101, 1000]:
    for s in ['a' * n, 'a' * n + 'b' * n, ('ab' * (n // 2 + 1))[:n]]:
        rt = rle.decode(rle.encode(s))
        if rt != s:
            print(json.dumps({'verdict': 'fail', 'witness': {'input_len': len(s), 'sample': s[:20]}}))
            sys.exit(0)

# Exhaustive small strings over '0', '1', '2', '3', 'a'
chars = '0123a'
count = 0
for length in range(1, 7):
    for tup in itertools.product(chars, repeat=length):
        s = ''.join(tup)
        count += 1
        no_digit = not any(c.isdigit() for c in s)
        try:
            rt = rle.decode(rle.encode(s))
            eq = (rt == s)
        except Exception as e:
            # If s has digits, e.g. '1' -> encode '11' -> decode '' != '1' (no exception for ASCII digits!)
            print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'exception': str(e)}}))
            sys.exit(0)
        if eq != no_digit:
            print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': rle.encode(s), 'decoded': rt}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'exhaustive_checked': count}}))
