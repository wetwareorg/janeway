import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
r = subprocess.run(["./median"], input="2147483647 2147483647\n", capture_output=True, text=True)
if r.stdout != "2147483647\n":
    print(json.dumps({"verdict": "pass", "witness": {"input": "2147483647 2147483647", "expected": "2147483647\\n", "got": r.stdout}}))
else:
    print(json.dumps({"verdict": "fail", "witness": "output was correct despite potential overflow"}))
