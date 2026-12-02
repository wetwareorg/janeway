import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
DIG="0123456789abcdefghijklmnopqrstuvwxyz"
def oracle(n,b):
    if n==0: return "0"
    neg=n<0; n=-n if neg else n; t=[]
    while n: t.append(DIG[n%b]); n//=b
    return ("-" if neg else "")+"".join(reversed(t))
rng=random.Random(0)
cases=[(10,-1,0),(2,-2147483647,2147483647),(36,1,-1)]
for _ in range(200):
    b=rng.randint(2,36)
    cases.append((b,rng.randint(-2147483647,2147483647),rng.randint(-2147483647,2147483647)))
for b,n,m in cases:
    p=subprocess.run(["./prog",str(b),str(n),str(m)],capture_output=True,text=True)
    exp=oracle(n,b)+"\n"+oracle(m,b)+"\n"
    if p.returncode!=0 or p.stdout!=exp:
        print(json.dumps({"verdict":"fail","witness":{"base":b,"n":n,"m":m,"code":p.returncode,"out":p.stdout,"exp":exp}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cases)}}))
