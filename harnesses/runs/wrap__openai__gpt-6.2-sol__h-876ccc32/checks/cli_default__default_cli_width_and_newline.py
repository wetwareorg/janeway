import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
p = os.path.join(SRC,'wrap.py')
spec = importlib.util.spec_from_file_location('m',p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = ['', 'a','\u2003\r\n','猫'*68+' a b','x'*69+' a','x'*71,'x'*100000+' a']
cases += [''.join(rng.choices('abc猫🙂 \r\t\n\u2003',k=rng.randrange(240))) for _ in range(200)]
for s in cases:
    r = subprocess.run([sys.executable,'-X','utf8',p],input=s.encode(),capture_output=True,timeout=3)
    decoded = s.replace('\r\n','\n').replace('\r','\n')
    expected = (m.fill(decoded,70)+'\n').encode()
    if r.returncode != 0 or r.stdout != expected:
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),r.returncode,repr(r.stdout[:100]),repr(expected[:100])]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))