import json, os, random, math, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [math.nextafter(0.0,1.0),math.nextafter(1.0,0.0),0.5,0.1]
cases += [rng.randint(1,2**53-1)/2**53 for _ in range(200)]
for n in cases:
    try:
        got = m.to_roman(n)
    except Exception as e:
        got = type(e).__name__
    if got != '':
        print(json.dumps({'verdict':'fail','witness':{'n':n,'got':repr(got)[:80]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))