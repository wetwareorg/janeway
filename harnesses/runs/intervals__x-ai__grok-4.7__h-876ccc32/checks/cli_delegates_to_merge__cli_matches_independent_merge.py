import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
def oracle(xs):
    xs = sorted((list(p) for p in xs), key=lambda p: p[0])
    out = []
    for a, b in xs:
        if out and a < out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out
rng = random.Random(0)
batch = [[], [[0, 0]], [[-2**31, -2**31]], [[2**31 - 1, 2**31 - 1]], [[1, 3], [2, 6], [8, 10]]]
for _ in range(200):
    n = rng.randint(0, 6)
    batch.append([[rng.randint(-30, 30), rng.randint(-30, 30)] for _ in range(n)])
for xs in batch:
    arg = json.dumps(xs, separators=(',', ':'))
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    exp = json.dumps(oracle(xs), separators=(',', ':'))
    if p.returncode != 0 or p.stdout.strip() != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": p.stdout.strip(), "exp": exp}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(batch)}))
