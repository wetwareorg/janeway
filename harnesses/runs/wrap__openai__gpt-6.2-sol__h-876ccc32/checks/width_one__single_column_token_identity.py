import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = ['', 'a', ' ', 'a b', '🙂🙂\x1f猫\u2003a', 'x'*100000, '\ud800 \x00 '+str(-2**31)+' '+str(2**31-1)]
cases += [''.join(rng.choices('az猫🙂\u0301\u200b\u00a0\x1c \r\n',k=rng.randrange(400))) for _ in range(250)]
for s in cases:
    got = m.wrap(s,1)
    if got != s.split():
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),repr(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))