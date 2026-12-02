import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
kind=None
try:
    got=m.decode('a')
    kind='returned:'+repr(got)
except ValueError:
    kind='ValueError'
except Exception as e:
    kind=type(e).__name__
print(json.dumps({'verdict':'fail' if kind!='ValueError' else 'pass','witness':kind}))