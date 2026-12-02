import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
r = subprocess.run(["./median"], input="4 1 3 2\n", capture_output=True, text=True)
if r.stdout == "2\n":
    print(json.dumps({"verdict": "pass", "witness": "input '4 1 3 2' -> '2\\n'"}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"input": "4 1 3 2", "expected": "2\\n", "got": r.stdout}}))
