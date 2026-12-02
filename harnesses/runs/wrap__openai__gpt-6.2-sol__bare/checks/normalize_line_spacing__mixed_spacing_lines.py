import importlib.util,json,os,random
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(821); ws=' \t\r\n\v\f\x1c\x85\u2028\u2029\u2003\u00a0'; n=0
for t in ['',ws,ws*1000]+[''.join(r.choice(ws+'ab猫😀\u200b') for _ in range(r.randrange(120))) for _ in range(1800)]:
 for w in (1,2,3,17,10**100):
  n+=1
  for line in m.wrap(t,w):
   if not line or line!=' '.join(line.split()):
    print(json.dumps({'verdict':'fail','witness':[t[:100],str(w),line[:100]]})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))