import importlib.util, os, json, subprocess, sys
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
bad=None
for arg in ['1','4','1994','3999','0','4000','IV','iv','IIII','MCMXCIV','A','M1','']:
    proc=subprocess.run([sys.executable,p,arg],capture_output=True,text=True)
    try:
        exp=m.to_roman(int(arg)) if arg.isdigit() else m.from_roman(arg)
        exp_s=str(exp)
        if proc.returncode!=0 or proc.stdout.strip()!=exp_s:
            bad={'arg':arg,'stdout':proc.stdout,'code':proc.returncode,'exp':exp_s}; break
    except Exception as e:
        if proc.returncode==0:
            bad={'arg':arg,'stdout':proc.stdout,'exc':type(e).__name__}; break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else {'args':12}}))