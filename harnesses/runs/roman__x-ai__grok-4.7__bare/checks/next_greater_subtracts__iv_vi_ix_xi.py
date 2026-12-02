import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
exp={'IV':4,'VI':6,'IX':9,'XI':11}
got={k:m.from_roman(k) for k in exp}
ok=got==exp
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':got}))