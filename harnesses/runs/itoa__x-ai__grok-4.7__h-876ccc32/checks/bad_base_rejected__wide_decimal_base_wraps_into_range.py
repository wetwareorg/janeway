import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
err=b"itoa: base must be 2..36\n"
rng=random.Random(0)
cands=["4294967298","4294967306","4294967312","1","0","37","-1","-2147483648","2147483647","100","+37"]
for _ in range(200):
    cands.append(str(rng.choice([-2**31,-1,0,1,37,2**31-1,2**32+2,2**32+10,2**32+16,2**33+5,10**18])))
for s in cands:
    v=int(s)
    if 2<=v<=36: continue
    p=subprocess.run(["./prog",s,"0"],capture_output=True)
    if p.returncode!=2 or p.stderr!=err or p.stdout!=b"":
        print(json.dumps({"verdict":"fail","witness":{"base":s,"value":v,"code":p.returncode,"stdout":p.stdout.decode(),"stderr":p.stderr.decode()}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(cands)}}))
