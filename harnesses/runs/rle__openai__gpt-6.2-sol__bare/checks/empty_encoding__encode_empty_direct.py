import importlib.util,json,os,pathlib
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
try:
 y=m.encode(''); ok=y==''; w={'input':'','got':repr(y)[:80]}
except Exception as e: ok=False; w={'input':'','raised':type(e).__name__}
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':w}))