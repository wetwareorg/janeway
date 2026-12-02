import os, importlib.util, json, random
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

rng = random.Random(42)
pool = [chr(i) for i in range(0, 0x3000) if not chr(i).isdigit()] + ['😀', '½', 'Ⅳ', '-1', '+']
cases = ['', 'a', '½½Ⅳ', '-a+b', '\x00\x00\n\r']
for _ in range(500):
    ln = rng.randint(0, 80)
    s = ''.join(rng.choice(pool) for _ in range(ln))
    if all(not c.isdigit() for c in s):
        cases.append(s)

failed = None
for s in cases:
    try:
        rt = rle.decode(rle.encode(s))
        if rt != s:
            failed = {'input': s, 'got': rt}
            break
    except Exception as e:
        failed = {'input': s, 'error': repr(e)}
        break

if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(cases)}}))
