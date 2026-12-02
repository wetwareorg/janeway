import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
cases = [(-2**31, -2**31 + 3, -2**31 + 1, 2**31 - 1), (1, 3, 2, 6), (0, 2, 0, 5)]
for _ in range(200):
    a = rng.randint(-30, 30)
    c = rng.randint(a, a + 10)
    b = rng.randint(c + 1, c + 10)
    d = rng.randint(b + 1, b + 10)
    cases.append((a, b, c, d))
script = "const {merge}=require(process.argv[1]); const cs=JSON.parse(process.argv[2]); for (const [a,b,c,d] of cs){ const input=[[a,b],[c,d]]; merge(input); if(input[0][1]!==d){ console.log(JSON.stringify({verdict:'fail',witness:{a,b,c,d,end:input[0][1]}})); process.exit(0);} } console.log(JSON.stringify({verdict:'pass',witness:cs.length}));"
subprocess.run(["node", "-e", script, js, json.dumps(cases)], check=True)
