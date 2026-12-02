import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
res = subprocess.run(["./prog", "36", "35"], capture_output=True, text=True)
if res.stdout != "z\n":
    print(json.dumps({"verdict": "fail", "witness": "35"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "35"}))