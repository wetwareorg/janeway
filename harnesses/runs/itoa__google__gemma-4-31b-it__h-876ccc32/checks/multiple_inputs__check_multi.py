import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
res = subprocess.run(["./prog", "10", "1", "2"], capture_output=True, text=True)
if res.stdout != "1\n2\n":
    print(json.dumps({"verdict": "fail", "witness": ["1", "2"]}))
else:
    print(json.dumps({"verdict": "pass", "witness": ["1", "2"]}))