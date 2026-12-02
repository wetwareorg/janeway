import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(typeof require(process.argv[1]).total!=='function') process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31), (-2**31, -2**31 + 3), (0, 0), (2**31 - 1, 2**31 - 1)]
for _ in range(200):
    a = rng.randint(-80, 80)
    b = rng.randint(a, a + 40)
    cases.append((a, b))
script = "const {total}=require(process.argv[1]); const cs=JSON.parse(process.argv[2]); for (const [a,b] of cs){ const g=total([[a,b]]); if(g!==(b-a+1)){ console.log(JSON.stringify({verdict:'fail',witness:{a,b,got:g}})); process.exit(0);} } console.log(JSON.stringify({verdict:'pass',witness:cs.length}));"
subprocess.run(["node", "-e", script, js, json.dumps(cases)], check=True)
