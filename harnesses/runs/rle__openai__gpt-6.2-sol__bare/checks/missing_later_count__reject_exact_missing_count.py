import importlib.util,json,os,pathlib
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
x='1ab'; ok=False
try: d={'returned':repr(m.decode(x))[:80]}
except ValueError as e: ok=True; d={'raised':type(e).__name__}
except Exception as e: d={'raised':type(e).__name__}
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':{'input':x,**d}}))