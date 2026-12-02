import os, sys, json, random, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

special_chars = []
for cp in range(0x110000):
    ch = chr(cp)
    if not ch.isdigit() and (ch.isnumeric() or ch.isdecimal() or cp in (0, 9, 10, 13, 0xD800, 0xDFFF, 0xFEFF, 0x1F600)):
        special_chars.append(ch)

test_cases = ['', 'a' * 10, 'a' * 100, '\x00' * 15 + '\n' * 12]
for ch in special_chars[:200]:
    test_cases.append(ch)
    test_cases.append(ch * 12)

rng = random.Random(42)
pool = [c for c in (special_chars[:100] + list('abcdefXYZ!@# \t\n')) if not c.isdigit()]
for _ in range(500):
    s = ''.join(rng.choice(pool) * rng.randint(1, 25) for _ in range(rng.randint(0, 15)))
    test_cases.append(s)

for s in test_cases:
    if any(c.isdigit() for c in s):
        continue
    try:
        res = rle.decode(rle.encode(s))
        if res != s:
            print(json.dumps({'verdict': 'fail', 'witness': {'input': [ord(c) for c in s[:20]], 'got': [ord(c) for c in res[:20]]}}))
            sys.exit(0)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': [ord(c) for c in s[:20]], 'error': repr(e)}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(test_cases)}}))
