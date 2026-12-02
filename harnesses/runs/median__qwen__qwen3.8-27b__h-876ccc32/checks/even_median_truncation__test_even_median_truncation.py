import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
for inp, expected in [("1 2", "1\n"), ("2 3", "2\n"), ("-1 0", "0\n")]:
    r = subprocess.run(["./median"], input=inp, capture_output=True, text=True)
    if r.stdout != expected:
        print(json.dumps({"verdict": "fail", "witness": f"input={inp}, expected={repr(expected)}, got={repr(r.stdout)}"}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "all three truncation cases"}))