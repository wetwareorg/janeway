import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
res1 = subprocess.run(["./prog"], input="1 2", capture_output=True, text=True)
res2 = subprocess.run(["./prog"], input="1 2 a 3", capture_output=True, text=True)
if res1.stdout == res2.stdout:
    print(json.dumps({"verdict": "pass", "witness": "1 2 a 3"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "1 2 a 3"}))