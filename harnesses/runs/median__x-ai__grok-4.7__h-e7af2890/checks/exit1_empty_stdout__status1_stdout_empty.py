import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
rng=random.Random(0)
cs=[b"",b" ",b"\t",b"\n\n",b"foo",b"+",b"-",b"..",b"nope",b"\x00",b"x"*1000]
for i in range(20):
    cs.append(bytes(rng.choice(b"abc \t\n") for _ in range(rng.randint(0,30))))
for c in cs:
    p=subprocess.run(["./median"],input=c,capture_output=True)
    if p.returncode==1 and p.stdout!=b"":
        print(json.dumps({"verdict":"fail","witness":{"in":c[:40].decode("latin1"),"out":p.stdout.decode("latin1"),"rc":p.returncode}}))
        break
    if p.returncode!=1:
        print(json.dumps({"verdict":"fail","witness":{"in":c[:40].decode("latin1"),"rc":p.returncode,"note":"expected status 1"}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":len(cs)}))
