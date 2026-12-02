import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
bad=None
for n in list(range(1,50))+list(range(50,4000,1)):
    try:
        got=m.from_roman(m.to_roman(n))
    except Exception as e:
        bad={'n':n,'exc':type(e).__name__}; break
    if got!=n:
        bad={'n':n,'got':got,'roman':m.to_roman(n)}; break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else {'checked':'1..3999'}}))