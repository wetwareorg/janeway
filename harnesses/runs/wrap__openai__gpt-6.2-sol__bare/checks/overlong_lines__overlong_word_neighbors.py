import importlib.util,itertools,json,os
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
words=['x','猫😀','e\u0301','a'*31,'界'*1024]; n=0
for a,b,c in itertools.product(words,repeat=3):
 t=a+'\u2003'+b+'\t'+c
 for w in sorted({1,2,10**100}|{max(1,k+d) for k in (len(a),len(b),len(c),len(a)+1+len(b),len(b)+1+len(c)) for d in (-1,0,1)}):
  n+=1
  for line in m.wrap(t,w):
   if len(line)>w and len(line.split())!=1:
    print(json.dumps({'verdict':'fail','witness':{'words':[[x[:8],len(x)] for x in (a,b,c)],'width':str(w),'line_prefix':line[:40],'line_length':len(line)}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))