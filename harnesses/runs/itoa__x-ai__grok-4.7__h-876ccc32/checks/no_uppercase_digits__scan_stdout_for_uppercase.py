import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
rng=random.Random(0)
cases=[(b,n) for b in (2,11,36) for n in (-2147483647,-1,0,1,2147483647)]
for _ in range(200):
    cases.append((rng.randint(2,36),rng.randint(-2147483647,2147483647)))
for b,n in cases:
    p=subprocess.run(["./prog",str(b),str(n)],capture_output=True,text=True)
    if any("A"<=c<="Z" for c in p.stdout):
        print(json.dumps({"verdict":"fail","witness":{"base":b,"n":n,"out":p.stdout}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cases)}}))
