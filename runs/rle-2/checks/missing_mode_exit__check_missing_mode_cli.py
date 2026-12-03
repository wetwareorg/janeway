import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
if not os.path.isfile(script) or os.path.getsize(script) == 0:
    raise RuntimeError("missing or empty rle.py")

res = subprocess.run([sys.executable, script], input="aaab", text=True, capture_output=True)
if res.returncode != 1 or "list index out of range" not in res.stderr:
    print(json.dumps({"verdict": "fail", "witness": {"rc": res.returncode, "stderr": res.stderr[-200:]}}))
else:
    print(json.dumps({"verdict": "pass", "witness": 1}))
