import importlib.util,json,os,subprocess,sys
from pathlib import Path
p=Path(os.environ['JANEWAY_SRC'])/'wrap.py'; s=importlib.util.spec_from_file_location('src_wrap',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
for t in ('','a'*69+' b\nlast','café 猫\nnext'):
 expected=m.fill(t,70)+'\n'
 env=dict(os.environ,PYTHONIOENCODING='ascii:strict')
 bootstrap="import runpy,sys; p=sys.argv[1]; sys.argv=[p]; sys.stdin.reconfigure(encoding='utf-8',errors='strict'); runpy.run_path(p,run_name='__main__')"
 r=subprocess.run([sys.executable,'-c',bootstrap,str(p)],input=t.encode('utf-8'),capture_output=True,env=env,timeout=5)
 if r.returncode or r.stdout.decode('utf-8',errors='replace')!=expected:
  print(json.dumps({'verdict':'fail','witness':{'input':t,'stdout_encoding':'ascii:strict','returncode':r.returncode,'expected':expected,'stdout':r.stdout.decode('ascii',errors='replace'),'error':r.stderr.decode('ascii',errors='replace').splitlines()[-1:]}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':3}}))