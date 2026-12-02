import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [(s,w) for s in ['', 'a','猫猫 a 猫猫','a abc b abcd c','a '+'x'*100000+' b'] for w in [1,2,3,4,2**31-1,2**100]]
cases += [('\u2003'.join(rng.choice('ax猫🙂')*rng.randrange(1,31) for _ in range(rng.randrange(40))),rng.randrange(1,35)) for _ in range(250)]
for s,w in cases:
    expected = [word for word in s.split() if len(word)>w]
    actual = [line for line in m.wrap(s,w) if len(line)>w]
    if actual != expected:
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),w,repr(actual)[:100],repr(expected)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))