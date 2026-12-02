import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [(s,w) for s in ['', 'a','🙂 e\u0301\u2003猫\x1cZ','x'*100000+' y','\ud800\x00 \u200b'] for w in [1,2,2**31-1,2**100]]
cases += [(''.join(rng.choices('ab猫🙂\u0301\u200b\x00 \t\n\u0085\u2003',k=rng.randrange(250))),rng.randrange(1,41)) for _ in range(250)]
for s,w in cases:
    got = m.fill(s,w).split()
    if got != s.split():
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),w,str(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))