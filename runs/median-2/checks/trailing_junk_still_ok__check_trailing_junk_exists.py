import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
candidates = ["1 2 foo\n", "42abc", "-7 !@#\n", "10 20 \u00e9\n"]
found = None
for s in candidates:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    if p.returncode == 0 and p.stderr == b"" and p.stdout != b"":
        found = s
        break
if found is None:
    print(json.dumps({"verdict": "fail", "witness": candidates}))
else:
    print(json.dumps({"verdict": "pass", "witness": found}))
