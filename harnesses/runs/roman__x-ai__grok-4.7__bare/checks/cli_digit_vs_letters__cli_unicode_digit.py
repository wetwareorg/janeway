import importlib.util, os, json, subprocess, sys
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
arg='\u00b2'
proc=subprocess.run([sys.executable,p,arg],capture_output=True,text=True)
wit={'arg':arg,'isdigit':arg.isdigit(),'code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr[-200:]}
ok=True
try:
    exp=m.to_roman(int(arg)) if arg.isdigit() else m.from_roman(arg)
    ok=proc.returncode==0 and proc.stdout.strip()==str(exp)
    wit['exp']=str(exp)
except Exception as e:
    wit['direct']=type(e).__name__
    ok=proc.returncode!=0 and proc.stdout.strip()==''
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':wit}))