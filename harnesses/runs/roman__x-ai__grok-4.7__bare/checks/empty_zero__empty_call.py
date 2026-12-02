import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
try:
    got=m.from_roman('')
    ok=got==0
    wit={'got':got}
except Exception as e:
    ok=False; wit={'exc':type(e).__name__}
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':wit}))