import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
code = f'const {{ total }} = require("{os.path.join(SRC, "intervals.js")}"); console.log(JSON.stringify(total([])));'
res = subprocess.run(["node", "-e", code], capture_output=True, text=True)
if json.loads(res.stdout) == 0:
    print(json.dumps({"verdict": "pass", "witness": 1}))
else:
    print(json.dumps({"verdict": "fail", "witness": []}))