import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
rng=random.Random(0)
cases=[(b,n) for b in (2,36,10) for n in (0,1,2147483647)]
for _ in range(200):
    cases.append((rng.randint(2,36),rng.randint(0,2147483647)))
for b,n in cases:
    p=subprocess.run(["./prog",str(b),str(n)],capture_output=True,text=True)
    s=p.stdout[:-1] if p.stdout.endswith("\n") else p.stdout
    bad=int(s,b)!=n or s!=s.lower() or (n==0 and s!="0") or (n>0 and s.startswith("0"))
    if bad:
        print(json.dumps({"verdict":"fail","witness":{"base":b,"n":n,"got":s}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cases)}}))
