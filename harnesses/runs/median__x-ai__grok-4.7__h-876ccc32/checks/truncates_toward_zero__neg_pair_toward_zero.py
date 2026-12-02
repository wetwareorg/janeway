import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
for s in ("-3 -2\n", "-2 -3\n", "  -3\t-2"):
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    if p.stdout != b"-2\n":
        print(json.dumps({"verdict":"fail","witness":{"in":s,"out":p.stdout.decode(),"rc":p.returncode}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":3}))
