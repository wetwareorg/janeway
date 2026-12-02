import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [(s,w) for s in ['', 'a', '\u2003', '猫🙂', 'x'*100000] for w in [0,-1,-2**31,1-2**31,-2**100]]
cases += [(''.join(rng.choices('a猫🙂 \t\n', k=rng.randrange(100))), -rng.randrange(2**31)) for _ in range(200)]
for s,w in cases:
    for f in (m.wrap,m.fill):
        try:
            f(s,w)
        except Exception as e:
            if type(e) is ValueError and str(e) == 'width must be positive':
                continue
            got = [type(e).__name__, str(e)[:100]]
        else:
            got = 'returned normally'
        print(json.dumps({'verdict':'fail','witness':[f.__name__,s[:80],len(s),w,got]}))
        break
    else:
        continue
    break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)*2}))