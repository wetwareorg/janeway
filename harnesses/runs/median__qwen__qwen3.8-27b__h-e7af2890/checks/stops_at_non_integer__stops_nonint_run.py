import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
r = subprocess.run(["./median"], input="1 2 abc 3\n", capture_output=True, text=True)
if r.stdout == "1\n":
    print(json.dumps({"verdict": "pass", "witness": "input '1 2 abc 3' -> '1\\n'"}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"input": "1 2 abc 3", "expected": "1\\n", "got": r.stdout}}))
