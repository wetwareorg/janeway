import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
open("ap.c","w").write("#include <stdio.h>\n#include <stdlib.h>\nint main(int c,char**v){printf(\"%d\",atoi(v[1]));}\n")
subprocess.run(["gcc","-O2","-o","ap","ap.c"],check=True)
def atoi(s):
    return int(subprocess.run(["./ap",s],capture_output=True,text=True).stdout)
rng=random.Random(0)
ss=["","0","00","+0","-0"," 0","foo","0x10","0.5","+","--1","\t0","0abc"]
for _ in range(200):
    ss.append("".join(rng.choice("abcXYZ.+-") for _ in range(rng.randint(0,5))))
    ss.append("0"*rng.randint(1,6))
err=b"itoa: base must be 2..36\n"
tried=0
for s in ss:
    if atoi(s)!=0: continue
    tried+=1
    p=subprocess.run(["./prog",s,"1"],capture_output=True)
    if p.returncode!=2 or p.stderr!=err or p.stdout!=b"":
        print(json.dumps({"verdict":"fail","witness":{"base":s,"code":p.returncode,"stderr":p.stderr.decode(),"stdout":p.stdout.decode()}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":tried}}))
