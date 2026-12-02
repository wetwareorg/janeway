import json, os, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [('IL',49),('IIV',5),('MCMCM',2800)]
for s, want in cases:
    try:
        got = m.from_roman(s)
    except Exception as e:
        got = type(e).__name__
    if got != want:
        print(json.dumps({'verdict':'fail','witness':{'s':s,'got':repr(got)[:80],'want':want}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))