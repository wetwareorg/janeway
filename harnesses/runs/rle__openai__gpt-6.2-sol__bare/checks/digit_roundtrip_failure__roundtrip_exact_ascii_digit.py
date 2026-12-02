import importlib.util,json,os,pathlib
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
w={'input':'7'}
try:
 z=m.encode('7'); w['encoded']=repr(z)[:80]; y=m.decode(z); ok=y==''; w['decoded']=repr(y)[:80]
except Exception as e: ok=False; w['raised']=type(e).__name__
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':w}))