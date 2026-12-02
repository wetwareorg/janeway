import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
wit={}
ok=True
for arg in ('A','M1'):
    try:
        m.from_roman(arg)
        wit[arg]='no-raise'; ok=False
    except KeyError:
        wit[arg]='KeyError'
    except Exception as e:
        wit[arg]=type(e).__name__; ok=False
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':wit}))