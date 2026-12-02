import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
res = subprocess.run(["./prog"], input="10 a 20", capture_output=True, text=True)
if res.stdout == "10\n":
    print(json.dumps({"verdict": "pass", "witness": "10 a 20"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "10 a 20"}))