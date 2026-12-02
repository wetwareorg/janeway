import os, sys, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

x0 = '1a'
x1 = 'a' * 111
e0 = rle.encode(x0)
e1 = rle.encode(x1)
if x0 != x1 and e0 == e1:
    print(json.dumps({'verdict': 'fail', 'witness': {'x0': x0, 'x1_len': len(x1), 'encoded': e0}}))
    sys.exit(0)

# Search broader space if needed
seen = {}
candidates = ['1a', '2a', '11a', '1b', 'a'*111, 'a'*121, 'a'*211, 'b'*111]
for s in candidates:
    es = rle.encode(s)
    if es in seen and seen[es] != s:
        print(json.dumps({'verdict': 'fail', 'witness': {'x0': seen[es], 'x1': s, 'encoded': es}}))
        sys.exit(0)
    seen[es] = s

print(json.dumps({'verdict': 'pass', 'witness': len(candidates)}))
