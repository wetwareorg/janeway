import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
p = os.path.join(SRC,'wrap.py')
with open(p,'rb') as f:
    compile(f.read(),p,'exec')
rng = random.Random(0)
cases = [('猫','ascii'), ('🙂','utf-8'), ('','utf-8'), ('-2147483648x','utf-8'), ('2147483647.0','utf-8'), ('9'*5000,'utf-8'), ('\n','utf-8')]
cases += [('x'+''.join(rng.choices('1_ +\t猫🙂\u2028',k=rng.randrange(50))),rng.choice(['ascii','utf-8'])) for _ in range(200)]
for arg,encoding in cases:
    try:
        int(arg)
    except ValueError as e:
        expected = 'ValueError: '+str(e)
    else:
        continue
    env = dict(os.environ,PYTHONIOENCODING=encoding)
    r = subprocess.run([sys.executable,'-X','utf8',p,arg,'1'],input=b'',capture_output=True,env=env,timeout=3)
    last = r.stderr.decode(encoding).split('\n')[-2:-1]
    if r.returncode != 1 or r.stdout != b'' or last != [expected]:
        print(json.dumps({'verdict':'fail','witness':[arg[:80],encoding,r.returncode,repr(r.stdout[:80]),last[0][:150] if last else None,expected[:150]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))