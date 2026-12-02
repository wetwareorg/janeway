import importlib.util, json, os
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
cases = [('encode','aaab','3a1b'), ('decode','3a1b','aaab'), ('encode','',''), ('decode','',''), ('encode','a','1a')]
for name, s, want in cases:
    try:
        got = getattr(m, name)(s)
    except Exception as e:
        got = repr(e)
    if got != want:
        print(json.dumps({'verdict':'fail','witness':[name,s,want,repr(got)]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))