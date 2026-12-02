import importlib.util,json,os,random
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(59); n=0
for t in ['', '\n','\r\n','\u2028','a\n','a b\n\n','a '*20000]+[''.join(r.choice('ab 猫😀\n\r\u2028\x00') for _ in range(r.randrange(200))) for _ in range(600)]:
 for w in (1,2,3,70,10**100):
  n+=1; got=m.fill(t,w); expected='\n'.join(m.wrap(t,w))
  if got!=expected or got.endswith('\n'):
   print(json.dumps({'verdict':'fail','witness':{'text_prefix':t[:50],'text_length':len(t),'width':str(w),'actual_tail':got[-40:],'expected_tail':expected[-40:]}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))