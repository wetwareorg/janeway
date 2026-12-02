import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
res = subprocess.run(["node", os.path.join(SRC, "intervals.js"), "invalid"], capture_output=True, text=True)
if res.returncode == 1:
    print(json.dumps({"verdict": "pass", "witness": "invalid"}))
else:
    print(json.dumps({"verdict": "fail", "witness": res.returncode}))