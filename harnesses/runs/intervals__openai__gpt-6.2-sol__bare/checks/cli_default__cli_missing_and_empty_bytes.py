import json, os, subprocess
p=os.path.join(os.environ['JANEWAY_SRC'],'intervals.js')
if not os.path.isfile(p): raise FileNotFoundError(p)
for args in ([], [''], ['', '[[1,2]]']):
 r=subprocess.run(['node',p,*args],capture_output=True,timeout=5)
 if r.returncode or r.stdout != b'[]\n':
  print(json.dumps({'verdict':'fail','witness':{'args':args,'status':r.returncode,'stdout':repr(r.stdout[:160]),'stderr':repr(r.stderr[:160])}}));break
else:
 print(json.dumps({'verdict':'pass','witness':{'cases':3,'stdout':'[]\n'}}))