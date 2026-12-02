import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
res = subprocess.run(["./prog"], input="a 1 2", capture_output=True, text=True)
if res.stderr == "median: no input\n" and res.returncode == 1:
    print(json.dumps({"verdict": "pass", "witness": "a 1 2"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "a 1 2"}))