import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
r = subprocess.run(["./itoa", "10", "99999999999999999999"], capture_output=True, text=True)
if r.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": {"exit": r.returncode, "stdout": repr(r.stdout), "stderr": repr(r.stderr)}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": {"exit": 0, "stdout": repr(r.stdout)}}))