import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
def run(b):
    p=subprocess.run(["./median"],input=b,capture_output=True)
    return p.returncode,p.stdout,p.stderr
rng=random.Random(0)
cs=[b"",b" ",b"\t",b"\n",b" \t\n",b"foo",b"+",b"-",b".",b"abc def",b"nan",b"inf",b"--1",b"++2",b"\x00",b"\xff",b"\xef\xbc\x91",b"foo 5",b"\nbar\n9"]
for i in range(30):
    cs.append(bytes(rng.choice(b"abcxyz+-. \t\n") for _ in range(rng.randint(0,20))))
for c in cs:
    rc,out,err=run(c)
    if rc!=1:
        print(json.dumps({"verdict":"fail","witness":{"in":c.decode("latin1"),"rc":rc,"out":out.decode("latin1"),"err":err.decode("latin1")}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":len(cs)}))
