import importlib.util,json,os,pathlib
p=pathlib.Path(os.environ['JANEWAY_SRC'])/'rle.py'
s=importlib.util.spec_from_file_location('rle',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
n=0
for i in range(0x110000):
 c=chr(i)
 if c.isdigit(): continue
 n+=1; x='0'+c
 try: y=m.decode(x); ok=y==''; d=repr(y)[:80] if not ok else ''
 except Exception as e: ok=False; d=type(e).__name__
 if not ok:
  print(json.dumps({'verdict':'fail','witness':{'input':x,'result_or_error':d}})); break
else: print(json.dumps({'verdict':'pass','witness':{'cases':n}}))