import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
r = subprocess.run(["./median"], input="", capture_output=True, text=True)
ok = (r.stderr == "median: no input\n" and r.returncode == 1)
if ok:
    print(json.dumps({"verdict": "pass", "witness": "empty input -> stderr 'median: no input\\n', exit 1"}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"stderr": r.stderr, "code": r.returncode}}))
