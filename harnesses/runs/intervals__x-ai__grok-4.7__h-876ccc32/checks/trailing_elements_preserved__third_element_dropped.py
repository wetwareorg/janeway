import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [[-2**31, -2**31, 0], [0, 0, 1], [2**31 - 1, 2**31 - 1, -1], [1, 2, 3]]
for _ in range(200):
    cases.append([rng.randint(-20, 20), rng.randint(-20, 20), rng.randint(-20, 20)])
for row in cases:
    arg = json.dumps([row], separators=(',', ':'))
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    if p.stdout.strip() != arg:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": p.stdout.strip()}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
