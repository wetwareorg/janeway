import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
cases = [[], [[1,3]], [[1,3],[2,6],[8,10]], [[5,5],[1,1],[3,3]], [[-10,-5],[0,5],[3,8]], [[-2**31,-2**31],[2**31-1,2**31-1]]]
for _ in range(200):
    n = rng.randint(0, 12)
    ivs = []
    for _ in range(n):
        a = rng.randint(-200, 200)
        b = rng.randint(a, a + rng.randint(0, 60))
        ivs.append([a, b])
    cases.append(ivs)
code = f"""const {{ merge }} = require({json.dumps(os.path.join(SRC, 'intervals.js'))});
const cases = {json.dumps(cases)};
for (const tc of cases) {{
  const r = merge(tc);
  for (let i = 1; i < r.length; i++) if (r[i][0] < r[i-1][0]) {{ console.log(JSON.stringify({{verdict:'fail',witness:tc}})); process.exit(0); }}
}}
console.log(JSON.stringify({{verdict:'pass',witness:cases.length+' cases'}}));
"""
r = subprocess.run(["node", "-e", code], capture_output=True, text=True)
if r.returncode != 0: sys.exit(1)
print(r.stdout.strip())