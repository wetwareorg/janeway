import importlib.util, os, json, numpy as np
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
vals=[np.int64(0),np.int32(-5),np.int64(4000),np.int64(10**15)]
bad=None
for n in vals:
    try:
        m.to_roman(int(n) if False else n)
        bad=int(n); break
    except ValueError:
        pass
    except Exception as e:
        bad={'n':int(n),'exc':type(e).__name__}; break
print(json.dumps({'verdict':'fail' if bad is not None else 'pass','witness':bad if bad is not None else [0,-5,4000]}))