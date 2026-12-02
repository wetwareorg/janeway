import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
tests = ["1", "42", "-5", "0", "1 2 3", "100 200 300 400", "-1 -2 -3", "7 7 7 7 7"]
for t in tests:
    r = subprocess.run(["./median"], input=t + "\n", capture_output=True, text=True)
    if r.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": t, "code": r.returncode}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"tried {len(tests)} inputs, all exited 0"}))
