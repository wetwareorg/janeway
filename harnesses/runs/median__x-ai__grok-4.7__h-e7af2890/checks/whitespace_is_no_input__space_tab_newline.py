import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","median",os.path.join(SRC,"median.c")],check=True,capture_output=True)
p=subprocess.run(["./median"],input=b" \t\n",capture_output=True)
ok=p.returncode==1 and p.stderr==b"median: no input\n"
w={"in":" \\t\\n","rc":p.returncode,"out":p.stdout.decode(),"err":p.stderr.decode()}
print(json.dumps({"verdict":"pass" if ok else "fail","witness":w}))
