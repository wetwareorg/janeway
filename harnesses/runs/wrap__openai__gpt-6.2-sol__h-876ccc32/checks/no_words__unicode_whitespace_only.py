import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
ws = [chr(i) for i in range(0x110000) if chr(i).isspace()]
cases = [(s,w) for s in ['', *ws, ''.join(ws)*2000] for w in [1,2,2**31-1,2**100]]
cases += [(''.join(rng.choices(ws,k=rng.randrange(300))), rng.choice([1,2,70,2**31-1])) for _ in range(200)]
for s,w in cases:
    a,b = m.wrap(s,w),m.fill(s,w)
    if a != [] or b != '':
        print(json.dumps({'verdict':'fail','witness':[s[:80],len(s),w,repr(a)[:100],repr(b)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))