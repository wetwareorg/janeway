import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
msg=b"median: no input\n"
rng=random.Random(0)
cs=[b"",b" ",b"\t\n",b"foo",b"+",b"0",b"1 2",b"-5",b"9 1 5",b"  +7",b"1\n2\n",b"-2147483648 2147483647",b"1 2 foo"]
for i in range(25):
    if rng.randrange(2)==0:
        cs.append(bytes(rng.choice(b"abc+- \n") for _ in range(rng.randint(0,8))))
    else:
        k=rng.randint(1,6)
        cs.append(" ".join(str(rng.randint(-1000,1000)) for _ in range(k)).encode())
for c in cs:
    p=subprocess.run(["./median"],input=c,capture_output=True)
    if (p.returncode==1)!=(p.stderr==msg):
        print(json.dumps({"verdict":"fail","witness":{"in":c.decode("latin1"),"rc":p.returncode,"err":p.stderr.decode("latin1"),"out":p.stdout.decode("latin1")}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":len(cs)}))
