import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
bad=None
for n in (0,-1,4000,4001,-4000,10**6,-(10**18),False):
    try:
        m.to_roman(n)
        bad=n; break
    except ValueError:
        pass
    except Exception as e:
        bad={'n':n,'exc':type(e).__name__}; break
print(json.dumps({'verdict':'fail' if bad is not None else 'pass','witness':bad if bad is not None else [0,-1,4000,4001]}))