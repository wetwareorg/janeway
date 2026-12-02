import os, sys, json, random, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

pairs = [
    ('\ud83d', '\ude00'),
    ('e', '\u0301'),
    ('\r', '\n'),
    ('0', '00'[0] if False else '1'),
    ('a', 'A'),
    ('\x00', '\x01'),
]

rng = random.Random(123)
alphabet = ['a', 'b', '0', '1', '\ud83d', '\ude00', '\u0301', 'e', '\n', '\r']
for _ in range(1000):
    a = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    b = ''.join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    if a[-1] != b[0]:
        pairs.append((a, b))

for a, b in pairs:
    assert len(a) > 0 and len(b) > 0 and a[-1] != b[0]
    lhs = rle.encode(a + b)
    rhs = rle.encode(a) + rle.encode(b)
    if lhs != rhs:
        print(json.dumps({'verdict': 'fail', 'witness': {'a': [ord(c) for c in a], 'b': [ord(c) for c in b]}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_pairs': len(pairs)}}))
