import os, sys, json, importlib.util, random

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

def check_string(s):
    no_digit = not any(ch.isdigit() for ch in s)
    try:
        rt = rle.decode(rle.encode(s))
        eq = (rt == s)
    except Exception as e:
        return False, {'input': s, 'error': type(e).__name__ + ': ' + str(e), 'no_char_isdigit': no_digit}
    if eq != no_digit:
        return False, {'input': s, 'decoded': rt, 'encoded': rle.encode(s), 'no_char_isdigit': no_digit}
    return True, None

candidates = [
    '', 'a', 'aa', 'ab', '0', '1', '1a', 'a1', '11', '22', '10a', '0a',
    '\u00b2', '\u00b3', '\u00b9', '\u2070', '\u0660', '\u0966', '\u2460', '\u00bc',
    'a\u00b2b', '\u00b2a', '1\u00b2', '\U00010a40'
]

# Add systematic scan of BMP and SMP characters
for cp in range(0, 0x20000, 1):
    ch = chr(cp)
    if ch.isdigit() or ch.isnumeric() or ch.isdecimal():
        candidates.append(ch)
        candidates.append(ch + 'a')
        candidates.append('a' + ch)

# Search for accidental roundtrips with digits
rng = random.Random(42)
alphabet = '0123456789ab'
for _ in range(5000):
    ln = rng.randint(1, 8)
    s = ''.join(rng.choice(alphabet) for _ in range(ln))
    candidates.append(s)

for s in candidates:
    ok, witness = check_string(s)
    if not ok:
        print(json.dumps({'verdict': 'fail', 'witness': witness}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(candidates)}}))
