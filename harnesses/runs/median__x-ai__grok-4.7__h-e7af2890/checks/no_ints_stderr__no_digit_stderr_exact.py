import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
msg=b"median: no input\n"
def run(b):
    return subprocess.run(["./median"],input=b,capture_output=True)
rng=random.Random(0)
cs=[b"",b" ",b"\t\n",b"foo",b"+",b"-",b".",b"nan",b"--",b"\x00\x01",b"\xef\xbc\x91",b"   bar"]
for i in range(20):
    cs.append(bytes(rng.choice(b"qwerty+- \n") for _ in range(rng.randint(0,15))))
for c in cs:
    p=run(c)
    if p.stderr!=msg:
        print(json.dumps({"verdict":"fail","witness":{"in":c.decode("latin1"),"err":p.stderr.decode("latin1"),"rc":p.returncode}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":len(cs)}))
