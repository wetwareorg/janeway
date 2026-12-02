import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
bad=None
for n in range(1,4000):
    try:
        r=m.to_roman(n)
    except Exception as e:
        bad={'n':n,'exc':type(e).__name__}; break
    if not isinstance(r,str):
        bad={'n':n,'type':type(r).__name__}; break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else {'checked':'1..3999'}}))