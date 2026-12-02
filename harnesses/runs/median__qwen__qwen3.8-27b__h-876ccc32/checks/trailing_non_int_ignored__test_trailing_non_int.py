import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
tests = [("1 2 3 abc", "2\n"), ("5 10 15 20 xyz", "12\n"), ("7 3 1 !", "3\n")]
for inp, expected in tests:
    r = subprocess.run(["./median"], input=inp, capture_output=True, text=True)
    if r.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": f"input={inp}, exit={r.returncode}"}))
        sys.exit(0)
    if r.stdout != expected:
        print(json.dumps({"verdict": "fail", "witness": f"input={inp}, expected={repr(expected)}, got={repr(r.stdout)}"}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "all three trailing-non-int cases"}))