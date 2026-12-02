import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
digits = '09²٣４𝟡①'
cases = [('', '', ''), ('', '', '²'), ('1a', 'a', '9'*10000), ('2🙂²', '🙂🙂', '٣①'), ('0x', '', '2147483647')]
for _ in range(250):
    pairs = [(rng.randrange(12),rng.choice('ab🙂\x00\n')) for _ in range(rng.randrange(12))]
    tail, suffix = (''.join(rng.choices(digits,k=rng.randrange(40))) for _ in range(2))
    cases.append((''.join(str(n)+c for n,c in pairs)+tail,''.join(c*n for n,c in pairs),suffix))
for base, want, suffix in cases:
    try:
        m.decode(base)
    except Exception:
        continue
    try:
        got = m.decode(base+suffix)
    except Exception as e:
        got = repr(e)
    if got != want:
        print(json.dumps({'verdict':'fail','witness':[base[:100],suffix[:100],len(suffix),want[:100],repr(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))