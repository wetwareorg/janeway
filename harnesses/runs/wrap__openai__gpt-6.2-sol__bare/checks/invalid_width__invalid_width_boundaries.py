import importlib.util,json,os
from pathlib import Path
p=Path(os.environ['JANEWAY_SRC'])/'wrap.py'
s=importlib.util.spec_from_file_location('src_wrap',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
n=0
for name in ('wrap','fill'):
 f=getattr(m,name)
 for t in ('',' \t\n','\u00a0','猫','x'*100000):
  for w in (False,0,-1,-2,-10**100):
   n+=1
   try: f(t,w)
   except Exception as e:
    if isinstance(e,ValueError) and str(e)=='width must be positive': continue
    got=[type(e).__name__,str(e)[:100]]
   else: got='returned normally'
   print(json.dumps({'verdict':'fail','witness':[name,t[:20],len(t),str(w),got]})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))