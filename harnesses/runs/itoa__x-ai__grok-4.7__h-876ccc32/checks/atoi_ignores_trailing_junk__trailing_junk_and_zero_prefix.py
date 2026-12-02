import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
DIG="0123456789abcdefghijklmnopqrstuvwxyz"
def oracle(n,b):
    t=[]
    while n: t.append(DIG[n%b]); n//=b
    return "".join(reversed(t))+"\n"
rng=random.Random(0)
cases=[(b,"xyz") for b in range(2,37)]
for _ in range(200):
    b=rng.randint(2,36)
    junk="".join(rng.choice("xyzABC") for _ in range(rng.randint(1,4)))
    cases.append((b,junk))
for b,junk in cases:
    p=subprocess.run(["./prog",str(b)+junk,"7"],capture_output=True,text=True)
    q=subprocess.run(["./prog",str(b),"foo"],capture_output=True,text=True)
    r=subprocess.run(["./prog",str(b),"0x10"],capture_output=True,text=True)
    if p.returncode!=0 or p.stdout!=oracle(7,b) or q.stdout!="0\n" or r.stdout!="0\n":
        print(json.dumps({"verdict":"fail","witness":{"base":b,"junk":junk,"p":p.stdout,"foo":q.stdout,"hex":r.stdout,"code":p.returncode}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cases)}}))
