import importlib.util,json,os
from pathlib import Path
s=importlib.util.spec_from_file_location('src_wrap',Path(os.environ['JANEWAY_SRC'])/'wrap.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
spaces=[chr(i) for i in range(0x110000) if chr(i).isspace()]
chars=set(spaces+list('\u200b\ufeff\x00\ud800猫😀'))
chars.update(chr(ord(c)+d) for c in spaces for d in (-1,1))
n=0
for t in ['', ''.join(spaces)*1000,'x'*100000]+[t for c in sorted(chars) for t in (c,c*4,' '+c+' ')]:
 for w in (1,2,10**100):
  n+=1
  if (m.wrap(t,w)==[]) != (t.split()==[]):
   print(json.dumps({'verdict':'fail','witness':[t[:30],len(t),str(w)]})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':n}}))