import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [1,2,3999,4000,4001,65536,1000000]
cases += [rng.randint(1,20000) for _ in range(200)]
for n in cases:
    try:
        got = m.from_roman('I'*n)
    except Exception as e:
        got = type(e).__name__
    if got != n:
        print(json.dumps({'verdict':'fail','witness':{'count':n,'got':repr(got)[:80]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))