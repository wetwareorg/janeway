import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
s=b" ".join([b"1"]*17)
p=subprocess.run(["./median"],input=s,capture_output=True)
ok=p.returncode==0 and p.stdout==b"1\n"
w={"n":17,"rc":p.returncode,"out":p.stdout.decode(),"err":p.stderr.decode()}
print(json.dumps({"verdict":"pass" if ok else "fail","witness":w}))
