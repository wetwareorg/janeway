import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
for t in ["abc 1 2 3", "hello world", "foo", "xyz 42 43"]:
    r = subprocess.run(["./median"], input=t, capture_output=True, text=True)
    if r.returncode != 1 or r.stderr != "median: no input\n":
        print(json.dumps({"verdict": "fail", "witness": f"input={t}, exit={r.returncode}, stderr={repr(r.stderr)}"}))
        sys.exit(0)
# Probe: '3.14 1 2' - first token '3.14' is not a valid int, but scanf reads 3
r = subprocess.run(["./median"], input="3.14 1 2", capture_output=True, text=True)
if r.returncode == 1 and r.stderr == "median: no input\n":
    print(json.dumps({"verdict": "pass", "witness": "all non-int-leading inputs treated as empty"}))
else:
    print(json.dumps({"verdict": "fail", "witness": f"input='3.14 1 2', exit={r.returncode}, stdout={repr(r.stdout)}, stderr={repr(r.stderr)}"}))