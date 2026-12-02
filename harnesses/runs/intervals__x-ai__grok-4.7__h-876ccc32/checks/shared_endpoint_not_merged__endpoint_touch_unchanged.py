import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31), (-2**31, 0), (0, 0), (2**31 - 2, 2**31 - 1)]
for _ in range(200):
    a = rng.randint(-50, 40)
    b = rng.randint(a, 50)
    cases.append((a, b))
for a, b in cases:
    xs = [[a, b], [b, b + 1]]
    arg = json.dumps(xs, separators=(',', ':'))
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    if p.stdout.strip() != arg:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": p.stdout.strip()}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
