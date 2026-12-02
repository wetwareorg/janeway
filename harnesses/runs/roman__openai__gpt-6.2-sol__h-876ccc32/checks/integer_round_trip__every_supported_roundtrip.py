import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [1,4,9,3999] + [rng.randint(1,3999) for _ in range(200)] + list(range(1,4000))
for n in cases:
    roman = None
    try:
        roman = m.to_roman(n)
        got = m.from_roman(roman)
    except Exception as e:
        got = type(e).__name__
    if got != n:
        print(json.dumps({'verdict':'fail','witness':{'n':n,'roman':repr(roman)[:100],'got':repr(got)[:80]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))