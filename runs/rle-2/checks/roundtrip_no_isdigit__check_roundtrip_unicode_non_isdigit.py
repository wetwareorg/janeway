import os, sys, random, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

special_chars = [ch for ch in ['½', '⅓', 'Ⅳ', '〇', ' ', '\n', '\r', '\t', '\x00', '-', '+', '.', 'e', 'a', 'Z', '🚀'] if not ch.isdigit()]
for cp in range(0, 0x3000):
    ch = chr(cp)
    if not ch.isdigit() and ch.isnumeric():
        special_chars.append(ch)

rng = random.Random(12345)
cases = ['', 'a', '½', '½½½', '--', '++', 'e10'] + special_chars
for _ in range(500):
    ln = rng.randint(0, 60)
    s = ''.join(rng.choice(special_chars) * rng.randint(1, 12) for _ in range(rng.randint(0, 8)))[:ln]
    if all(not c.isdigit() for c in s):
        cases.append(s)

for s in cases:
    enc = rle.encode(s)
    dec = rle.decode(enc)
    if dec != s:
        print(json.dumps({'verdict': 'fail', 'witness': {'s': s, 'enc': enc, 'dec': dec}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
