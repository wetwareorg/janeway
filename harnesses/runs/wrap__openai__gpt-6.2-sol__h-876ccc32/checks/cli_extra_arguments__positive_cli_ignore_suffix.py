import importlib.util, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
p = os.path.join(SRC,'wrap.py')
spec = importlib.util.spec_from_file_location('m',p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [('', '1'), ('a','+１'), ('猫 🙂','\u2003٢\t'), ('a bb c','2_147_483_647'), ('x'*100000+' b',str(2**100))]
cases += [(''.join(rng.choices('abc猫🙂 \r\n\u2003',k=rng.randrange(150))),rng.choice(['1',' +٢ ','0_3',str(rng.randrange(1,2**31))])) for _ in range(200)]
for s,arg in cases:
    tail = rng.choice([['--help'],['-0','x'],['', '非法', '999']])
    expected = (m.fill(s.replace('\r\n','\n').replace('\r','\n'),int(arg))+'\n').encode()
    r = subprocess.run([sys.executable,'-X','utf8',p,arg,*tail],input=s.encode(),capture_output=True,timeout=3)
    if r.returncode != 0 or r.stdout != expected:
        print(json.dumps({'verdict':'fail','witness':[s[:80],len(s),arg,tail,r.returncode,repr(r.stdout[:100]),repr(r.stderr[-100:])]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))