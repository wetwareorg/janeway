import importlib.util, json, os, random, sys
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(SRC, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(0)
samples = ['', 'a', 'a' * 10, 'a' * 105, '½', '½½½Ⅳ〇', '\x00\n\r\t', '😀' * 12]
pool = [c for c in [chr(i) for i in range(128)] + ['½', 'Ⅳ', '〇', 'é', '😀', '-'] if not c.isdigit()]
for _ in range(250):
    k = rng.randint(0, 40)
    s = ''.join(rng.choice(pool) * rng.randint(1, 12) for _ in range(k))[:200]
    samples.append(s)

for s in samples:
    if any(ch.isdigit() for ch in s):
        continue
    got = rle.decode(rle.encode(s))
    if got != s:
        print(json.dumps({'verdict': 'fail', 'witness': [s, got]}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(samples)}))
