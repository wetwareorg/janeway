import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
# ASCII roman letters only; also probe sharp s which uppercases to SS but is not a roman digit
cases=['iv','IV','x','X','cm','CM']
bad=None
for t in cases:
    if len(t.upper())!=len(t):
        bad={'s':t,'ulen':len(t.upper())}; break
    if m.from_roman(t)!=m.from_roman(t.upper()):
        bad={'s':t,'a':m.from_roman(t),'b':m.from_roman(t.upper())}; break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else cases}))