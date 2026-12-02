import importlib.util,json,os,random
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
r=random.Random(739); n=0
for t in ('','a a a','😀'*100000+'\u2028猫 猫',*( ''.join(r.choice(('a','a','bb','😀','e\u0301','\u200b','\ud800'))+r.choice((' ','\r\n','\x1c','\u00a0','\u202f','\t','')) for _ in range(r.randrange(80))) for _ in range(1500))):
 for w in (1,2,5,70,10**100):
  n+=1; a=t.split(); b=m.fill(t,w).split()
  if a!=b:
   i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
   print(json.dumps({'verdict':'fail','witness':{'text_prefix':t[:60],'text_length':len(t),'width':str(w),'first_difference':i,'expected':[x[:30] for x in a[i:i+2]],'actual':[x[:30] for x in b[i:i+2]]}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))