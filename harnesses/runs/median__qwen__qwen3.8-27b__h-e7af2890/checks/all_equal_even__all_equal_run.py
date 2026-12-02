import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
r = subprocess.run(["./median"], input="5 5 5 5\n", capture_output=True, text=True)
if r.stdout == "5\n":
    print(json.dumps({"verdict": "pass", "witness": "input '5 5 5 5' -> '5\\n'"}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"input": "5 5 5 5", "expected": "5\\n", "got": r.stdout}}))
