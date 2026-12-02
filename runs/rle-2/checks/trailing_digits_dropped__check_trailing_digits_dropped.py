import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
rle_path = os.path.join(SRC, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
dig_pool = ['0', '1', '9', '²', '³', '٣', '९']
x0_list = ['', '3a1b', '0x', '1a99', '1a²', '²', '123']
for _ in range(200):
    parts = [f"{rng.randint(0, 15)}{rng.choice(['a', 'b', '½', '😀'])}" for _ in range(rng.randint(0, 5))]
    tail = ''.join(rng.choice(dig_pool) for _ in range(rng.randint(0, 4)))
    x0_list.append(''.join(parts) + tail)

x1_list = ['', '0', '42', '²³', '٣९0'] + [''.join(rng.choice(dig_pool) for _ in range(rng.randint(1, 8))) for _ in range(40)]

tried = 0
for x0 in x0_list:
    base = rle.decode(x0)
    for x1 in x1_list:
        tried += 1
        got = rle.decode(x0 + x1)
        if got != base:
            print(json.dumps({'verdict': 'fail', 'witness': [x0, x1, got, base]}))
            sys.exit(0)

p = subprocess.run([sys.executable, rle_path, 'decode'], input='2a²9', text=True, capture_output=True, check=True)
if p.stdout != 'aa':
    print(json.dumps({'verdict': 'fail', 'witness': ['cli', p.stdout]}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': tried}))
