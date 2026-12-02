import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
r = subprocess.run(["./median"], input="", capture_output=True, text=True)
if r.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": f"exit={r.returncode}"}))
    sys.exit(0)
if r.stderr != "median: no input\n":
    print(json.dumps({"verdict": "fail", "witness": f"stderr={repr(r.stderr)}"}))
    sys.exit(0)
if r.stdout != "":
    print(json.dumps({"verdict": "fail", "witness": f"stdout={repr(r.stdout)}"}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "empty input"}))