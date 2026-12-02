import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
want = {"1 3 2": "2\n", "1 2 3 4": "2\n", "7": "7\n"}
for s, exp in want.items():
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    if p.stdout.decode() != exp:
        print(json.dumps({"verdict":"fail","witness":{"in":s,"out":p.stdout.decode(),"exp":exp}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":3}))
