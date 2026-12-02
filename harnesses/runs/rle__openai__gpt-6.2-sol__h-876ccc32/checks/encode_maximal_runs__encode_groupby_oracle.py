import importlib.util, itertools, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
alphabet = 'ab0²٣🙂\n\x00\ud800\u0301'
cases = ['', 'a', '🙂', str(-2**31), str(2**31-1), 'a'*100000+'🙂']
for _ in range(250):
    cases.append(''.join(rng.choice(alphabet)*rng.randrange(1, 20) for _ in range(rng.randrange(30))))
for s in cases:
    want = ''.join(str(sum(1 for _ in group))+ch for ch, group in itertools.groupby(s))
    try:
        got = m.encode(s)
    except Exception as e:
        got = repr(e)
    if got != want:
        print(json.dumps({'verdict':'fail','witness':{'input_prefix':s[:120],'length':len(s),'expected':want[:120],'actual':repr(got)[:120]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))