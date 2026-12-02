import os, sys, json, itertools, random, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Note: every run in encode(s) produces <len><char>. If s has a digit d of run k,
# encode emits str(k)+d, which has only digits and gets merged into the next non-digit's count (growing its length enormously or dropping if at end).
# Wait: if a non-digit 'a' is preceded by '0's? E.g., '0' run of k -> str(k)+'0' followed by '1a' -> count is int(str(k)+'01') >= 101 > len!
# Check small strings exhaustively over {'0','1','2','a','b'}
alphabet = ['0', '1', '2', '9', 'a', 'b']
for ln in range(1, 7):
    for tup in itertools.product(alphabet, repeat=ln):
        s = ''.join(tup)
        if not any(ch.isdigit() for ch in s):
            continue
        dec = rle.decode(rle.encode(s))
        if dec == s:
            print(json.dumps({'verdict': 'fail', 'witness': s}))
            sys.exit(0)

rng = random.Random(99)
for _ in range(1000):
    ln = rng.randint(1, 15)
    s = ''.join(rng.choice('0123456789abc') for _ in range(ln))
    if any(ch.isdigit() for ch in s):
        if rle.decode(rle.encode(s)) == s:
            print(json.dumps({'verdict': 'fail', 'witness': s}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'searched up to len 6 + 1000 random'}))
