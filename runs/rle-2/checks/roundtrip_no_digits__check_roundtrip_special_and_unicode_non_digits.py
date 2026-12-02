import os, sys, json, random, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

specials = [
    '', 'a', 'aaab', 'a' * 15, '-', '--', '+', '+-', ' ', '   ', '\n', '\t\r\n',
    '\x00', '\x00\x00a', '½', '½½', 'Ⅳ', '〇', '_', 'a_b', '\ud800'
]
# Check all BMP characters that are not isdigit
non_digit_Pool = [chr(c) for c in range(0, 0x3000) if not chr(c).isdigit()]
rng = random.Random(12345)
for _ in range(500):
    ln = rng.randint(0, 40)
    s = ''.join(rng.choice(non_digit_Pool) for _ in range(ln))
    specials.append(s)

for s in specials:
    if any(ch.isdigit() for ch in s):
        continue
    try:
        rt = rle.decode(rle.encode(s))
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'error': str(e)}}))
        sys.exit(0)
    if rt != s:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'roundtrip': rt}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(specials)}))
