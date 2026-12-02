import os, sys, random, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(99)
alphabet = ['a', 'b', '1', '0', ' ', '\n', 'é', '²']
for _ in range(1000):
    x0 = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    x1 = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    if x0[-1] != x1[0]:
        lhs = rle.encode(x0 + x1)
        rhs = rle.encode(x0) + rle.encode(x1)
        if lhs != rhs:
            print(json.dumps({'verdict': 'fail', 'witness': {'x0': x0, 'x1': x1, 'lhs': lhs, 'rhs': rhs}}))
            sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 1000}))
