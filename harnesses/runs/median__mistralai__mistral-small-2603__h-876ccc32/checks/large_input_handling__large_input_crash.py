import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]

# Generate 2^20 integers
inputs = [str(i) for i in range(1048576)]
proc = subprocess.run(
    ["./median"],
    input=" ".join(inputs).encode(),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=os.getcwd()
)

if proc.returncode != 0 or proc.stderr:
    print(json.dumps({"verdict": "fail", "witness": {"returncode": proc.returncode, "stderr": proc.stderr.decode().strip()}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "completed"}))
