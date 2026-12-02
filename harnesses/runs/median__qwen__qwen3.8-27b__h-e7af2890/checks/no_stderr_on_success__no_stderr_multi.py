import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
tests = ["1", "1 2", "3 1 2", "-5 0 5", "100 200 300 400 500", "2147483647", "-2147483648"]
for t in tests:
    r = subprocess.run(["./median"], input=t + "\n", capture_output=True, text=True)
    if r.stderr != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": t, "stderr": r.stderr}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"tried {len(tests)} inputs, no stderr"}))
