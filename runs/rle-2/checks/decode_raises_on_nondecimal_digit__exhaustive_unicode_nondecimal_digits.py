import os, sys, json, importlib.util, random

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

nondec_digits = [chr(cp) for cp in range(0x110000) if chr(cp).isdigit() and not chr(cp).isdecimal()]
nondigits = ['a', ' ', '\n', '-', '0' + 'x', '\x00', '\ufffd', '½', 'Ⅳ']
nondigits = [c for c in ['a', ' ', '\n', '-', '\x00', '\ufffd', '½', 'Ⅳ'] if not c.isdigit()]

def has_premise(s):
    seen = False
    for ch in s:
        if ch.isdigit() and not ch.isdecimal():
            seen = True
        elif seen and not ch.isdigit():
            return True
    return False

tried = 0
for d in nondec_digits:
    for nd in nondigits:
        for s in [d + nd, d + d + nd, 'a' + d + nd, d + '5' + nd]:
            if not has_premise(s):
                continue
            tried += 1
            enc = rle.encode(s)
            try:
                res = rle.decode(enc)
                print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': enc, 'decoded': res}}))
                sys.exit(0)
            except ValueError:
                pass

rng = random.Random(42)
pool = nondec_digits[:30] + nondigits + ['0', '1', '9', 'b', 'c']
for _ in range(2000):
    s = ''.join(rng.choice(pool) for _ in range(rng.randint(2, 12)))
    if not has_premise(s):
        continue
    tried += 1
    enc = rle.encode(s)
    try:
        res = rle.decode(enc)
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': enc, 'decoded': res}}))
        sys.exit(0)
    except ValueError:
        pass

print(json.dumps({'verdict': 'pass', 'witness': {'nondec_digit_count': len(nondec_digits), 'cases_tried': tried}}))
