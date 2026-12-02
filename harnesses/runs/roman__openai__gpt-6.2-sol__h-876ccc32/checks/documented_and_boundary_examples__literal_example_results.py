import json, os, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [(m.to_roman,1994,'MCMXCIV'),(m.from_roman,'MCMXCIV',1994),(m.to_roman,1,'I'),(m.from_roman,'',0)]
for fn, arg, want in cases:
    try:
        got = fn(arg)
    except Exception as e:
        got = type(e).__name__
    if got != want:
        print(json.dumps({'verdict':'fail','witness':{'function':fn.__name__,'arg':arg,'got':repr(got)[:80],'want':want}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))