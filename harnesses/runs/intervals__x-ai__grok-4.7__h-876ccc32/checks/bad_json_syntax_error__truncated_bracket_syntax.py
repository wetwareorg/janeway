import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
p = subprocess.run(["node", js, "["], capture_output=True, text=True)
if p.returncode != 1 or "Unexpected end of JSON input" not in p.stderr:
    print(json.dumps({"verdict": "fail", "witness": {"code": p.returncode, "stderr": p.stderr[-200:]}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"code": 1}}))
