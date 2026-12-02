import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
alphabet = 'aZⅣ½🙂\r\n\x00\udfff\u0301-+'
cases = ['', 'a', 'Ⅳ', '½', '🙂'*100000, chr(0x10ffff)]
for _ in range(250):
    pool = alphabet + ''.join(c for c in (chr(rng.randrange(0x110000)) for _ in range(20)) if not c.isdigit())
    cases.append(''.join(rng.choice(pool)*rng.randrange(1, 10) for _ in range(rng.randrange(35))))
for s in cases:
    assert not any(map(str.isdigit,s))
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        got = repr(e)
    if got != s:
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),repr(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))