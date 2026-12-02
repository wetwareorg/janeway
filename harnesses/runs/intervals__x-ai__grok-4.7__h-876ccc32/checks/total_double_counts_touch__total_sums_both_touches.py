import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(typeof require(process.argv[1]).total!=='function') process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31 + 1, -2**31 + 2), (-1, 0, 1), (0, 1, 2)]
for _ in range(200):
    a = rng.randint(-40, 40)
    b = a + rng.randint(1, 15)
    c = b + rng.randint(1, 15)
    cases.append((a, b, c))
script = "const {total}=require(process.argv[1]); const cs=JSON.parse(process.argv[2]); for (const [a,b,c] of cs){ const exp=(b-a+1)+(c-b+1); const g=total([[a,b],[b,c]]); if(g!==exp){ console.log(JSON.stringify({verdict:'fail',witness:{a,b,c,got:g,exp}})); process.exit(0);} } console.log(JSON.stringify({verdict:'pass',witness:cs.length}));"
subprocess.run(["node", "-e", script, js, json.dumps(cases)], check=True)
