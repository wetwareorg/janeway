import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
res = subprocess.run(["./prog", "10", "abc"], capture_output=True, text=True)
if res.stdout != "0\n":
    print(json.dumps({"verdict": "fail", "witness": "abc"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "abc"}))