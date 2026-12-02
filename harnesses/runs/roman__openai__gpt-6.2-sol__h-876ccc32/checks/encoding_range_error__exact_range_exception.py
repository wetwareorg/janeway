import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [0,-1,4000,4001,-2**31,2**31-1,-10**100,10**100]
cases += [rng.choice((-1,1))*rng.randrange(4000,10**30) for _ in range(200)]
want = 'roman numerals cover 1..3999'
for n in cases:
    try:
        got = 'returned ' + repr(m.to_roman(n))[:80]
    except Exception as e:
        if type(e) is ValueError and str(e) == want:
            continue
        got = type(e).__name__ + ': ' + str(e)
    print(json.dumps({'verdict':'fail','witness':{'n':n,'got':got[:120]}}))
    break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))