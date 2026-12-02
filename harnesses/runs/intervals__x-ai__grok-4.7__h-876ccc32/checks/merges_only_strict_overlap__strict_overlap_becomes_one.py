import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31 + 2, -2**31, 2**31 - 1), (0, 1, 0, -5), (5, 9, 8, 1)]
for _ in range(200):
    a = rng.randint(-40, 40)
    c = rng.randint(a, a + 15)
    b = rng.randint(c + 1, c + 15)
    d = rng.randint(-40, 40)
    cases.append((a, b, c, d))
for a, b, c, d in cases:
    arg = json.dumps([[a, b], [c, d]], separators=(',', ':'))
    exp = json.dumps([[a, max(b, d)]], separators=(',', ':'))
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    if p.stdout.strip() != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": p.stdout.strip(), "exp": exp}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
