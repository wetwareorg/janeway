import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
res = subprocess.run(["node", os.path.join(SRC, "intervals.js"), "[[1,3],[2,6],[8,10]]"], capture_output=True, text=True)
if res.stdout.strip() == "[[1,6],[8,10]]":
    print(json.dumps({"verdict": "pass", "witness": "[[1,3],[2,6],[8,10]]"}))
else:
    print(json.dumps({"verdict": "fail", "witness": res.stdout}))