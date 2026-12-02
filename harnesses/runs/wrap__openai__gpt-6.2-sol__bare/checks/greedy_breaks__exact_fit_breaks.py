import importlib.util,itertools,json,os
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
n=0
for k in range(2,6):
 for words in itertools.product(('a','bb','e\u0301','😀','界'*7),repeat=k):
  t='\u2028'.join(words)
  for w in range(1,len(t)+2):
   n+=1; lines=m.wrap(t,w)
   for a,b in zip(lines,lines[1:]):
    parts=b.split()
    if not parts or len(a)+1+len(parts[0])<=w:
     print(json.dumps({'verdict':'fail','witness':[t,w,a,b]})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))