import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
for _ in range(200):
    a, b = rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6)
    x0 = [[a, b]]
    code = f'const {{ merge }} = require("{os.path.join(SRC, "intervals.js")}"); console.log(JSON.stringify(merge({json.dumps(x0)})));'
    res = subprocess.run(["node", "-e", code], capture_output=True, text=True)
    if json.loads(res.stdout) != x0:
        print(json.dumps({"verdict": "fail", "witness": x0}))
        sys.exit()
print(json.dumps({"verdict": "pass", "witness": 200}))