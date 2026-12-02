import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(typeof require(process.argv[1]).total!=='function') process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(0, -1), (2**31 - 1, -2**31), (1, 0), (-5, -9)]
for _ in range(200):
    b = rng.randint(-50, 50)
    a = b + rng.randint(1, 30)
    cases.append((a, b))
for a, b in cases:
    arg = json.dumps([[a, b]], separators=(',', ':'))
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    script = "const {total}=require(process.argv[1]); console.log(total(JSON.parse(process.argv[2])));"
    t = subprocess.run(["node", "-e", script, js, arg], capture_output=True, text=True, check=True)
    exp = b - a + 1
    if p.stdout.strip() != arg or int(t.stdout.strip()) != exp:
        print(json.dumps({"verdict": "fail", "witness": {"a": a, "b": b, "stdout": p.stdout.strip(), "total": t.stdout.strip()}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
