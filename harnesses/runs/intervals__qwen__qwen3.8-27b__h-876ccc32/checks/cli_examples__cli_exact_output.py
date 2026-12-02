import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r1 = subprocess.run(["node", js, "[[1,3],[2,6],[8,10]]"], capture_output=True, text=True)
if r1.returncode != 0: sys.exit(1)
out1 = r1.stdout.strip()
if out1 != "[[1,6],[8,10]]":
    print(json.dumps({"verdict": "fail", "witness": {"input": "[[1,3],[2,6],[8,10]]", "got": out1}}))
    sys.exit(0)
r2 = subprocess.run(["node", js], capture_output=True, text=True)
if r2.returncode != 0: sys.exit(1)
out2 = r2.stdout.strip()
if out2 != "[]":
    print(json.dumps({"verdict": "fail", "witness": {"input": "(no arg)", "got": out2}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "both CLI examples matched"}))