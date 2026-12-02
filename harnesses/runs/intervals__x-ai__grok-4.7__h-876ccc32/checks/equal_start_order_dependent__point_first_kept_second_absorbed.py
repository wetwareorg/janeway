import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31 + 1), (-1, 0), (0, 1), (2**31 - 2, 2**31 - 1)]
for _ in range(200):
    a = rng.randint(-60, 60)
    b = a + rng.randint(1, 25)
    cases.append((a, b))
for a, b in cases:
    first = json.dumps([[a, a], [a, b]], separators=(',', ':'))
    second = json.dumps([[a, b], [a, a]], separators=(',', ':'))
    exp2 = json.dumps([[a, b]], separators=(',', ':'))
    p1 = subprocess.run(["node", js, first], capture_output=True, text=True)
    p2 = subprocess.run(["node", js, second], capture_output=True, text=True)
    if p1.stdout.strip() != first or p2.stdout.strip() != exp2:
        print(json.dumps({"verdict": "fail", "witness": {"a": a, "b": b, "first": p1.stdout.strip(), "second": p2.stdout.strip()}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
