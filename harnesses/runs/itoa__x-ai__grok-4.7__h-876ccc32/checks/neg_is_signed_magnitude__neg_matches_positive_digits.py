import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
DIG="0123456789abcdefghijklmnopqrstuvwxyz"
def oracle(n,b):
    t=[]
    while n: t.append(DIG[n%b]); n//=b
    return "".join(reversed(t)) or "0"
rng=random.Random(0)
cases=[(b,n) for b in (2,36,10) for n in (1,2147483647)]
for _ in range(200):
    cases.append((rng.randint(2,36),rng.randint(1,2147483647)))
for b,n in cases:
    p=subprocess.run(["./prog",str(b),str(-n)],capture_output=True,text=True)
    exp="-"+oracle(n,b)+"\n"
    if p.stdout!=exp:
        print(json.dumps({"verdict":"fail","witness":{"base":b,"n":n,"got":p.stdout,"exp":exp}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cases)}}))
