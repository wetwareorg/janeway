import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
r = subprocess.run(["./itoa", "10"], capture_output=True, text=True)
if r.returncode != 2:
    print(json.dumps({"verdict": "fail", "witness": {"exit": r.returncode}}))
    sys.exit(0)
if r.stderr != "usage: itoa BASE N...\n":
    print(json.dumps({"verdict": "fail", "witness": {"stderr": repr(r.stderr)}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "itoa 10 -> exit 2, correct stderr"}))