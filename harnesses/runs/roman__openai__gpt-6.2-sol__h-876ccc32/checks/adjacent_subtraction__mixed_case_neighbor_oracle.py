import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
letters = 'IVXLCDMivxlcdm'
values = dict(zip('IVXLCDM',(1,5,10,50,100,500,1000)))
cases = ['',*letters,'IiV','mCmCm','IVXLCDM','MDCLXVI']
cases += [''.join(rng.choices(letters,k=rng.randrange(100))) for _ in range(250)]
for s in cases:
    v = [values[c] for c in s.upper()]
    want = sum(v) - 2*sum(a for a,b in zip(v,v[1:]) if a < b)
    try:
        got = m.from_roman(s)
    except Exception as e:
        got = type(e).__name__
    if got != want:
        print(json.dumps({'verdict':'fail','witness':{'s':s,'got':repr(got)[:80],'want':want}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))