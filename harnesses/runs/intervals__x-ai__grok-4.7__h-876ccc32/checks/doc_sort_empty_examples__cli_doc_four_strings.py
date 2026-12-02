import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
cases = [("[[1,3],[2,6],[8,10]]", "[[1,6],[8,10]]"), ("[[8,10],[1,3]]", "[[1,3],[8,10]]"), ("[]", "[]"), ("", "[]")]
for arg, exp in cases:
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    got = p.stdout.strip()
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": p.stdout, "code": p.returncode}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": 4}))
