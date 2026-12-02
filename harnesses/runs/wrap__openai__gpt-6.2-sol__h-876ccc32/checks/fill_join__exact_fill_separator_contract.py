import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [(s,w) for s in ['', '\r\n\u2003','a','a b c\n','猫 🙂\u2028e\u0301','x'*100000+' y'] for w in [1,2,3,70,2**31-1,2**100]]
cases += [(''.join(rng.choices('abcd猫🙂\u2003\n\r \x00',k=rng.randrange(300))),rng.randrange(1,81)) for _ in range(250)]
for s,w in cases:
    lines = m.wrap(s,w)
    expected = ''.join(line if i == 0 else '\n'+line for i,line in enumerate(lines))
    actual = m.fill(s,w)
    if actual != expected:
        print(json.dumps({'verdict':'fail','witness':[s[:80],len(s),w,repr(actual)[:100],repr(expected)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))