import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
MAX_SAFE = 2**53 - 1
cases = [
    [1, 0],
    [0, -1],
    [2**31 - 1, -(2**31)],
    [MAX_SAFE, -MAX_SAFE],
    [MAX_SAFE, -MAX_SAFE + 1],
    [MAX_SAFE - 1, -MAX_SAFE],
    [MAX_SAFE, -2],
]
for _ in range(250):
    u = rng.randint(-10**9, 10**9)
    v = rng.randint(-10**9, 10**9)
    if u == v:
        u += 1
    cases.append([max(u, v), min(u, v)])
js = r'''
const path = require("path");
const { merge, total } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const cases = JSON.parse(process.argv[1]).map(p => p.map(Number));
let tried = 0;
for (const [a, b] of cases) {
  if (!(Number.isSafeInteger(a) && Number.isSafeInteger(b) && a > b)) continue;
  const m = merge([[a, b]]);
  const t = total([[a, b]]);
  const exact = BigInt(b) - BigInt(a) + 1n;
  tried++;
  const mergeOk = m.length === 1 && m[0][0] === a && m[0][1] === b;
  const totalOk = Number.isFinite(t) && Math.floor(t) === t && BigInt(t) === exact && t <= 0;
  if (!mergeOk || !totalOk) {
    console.log(JSON.stringify({ verdict: "fail", witness: { a, b, merge: m, total: t, exact: exact.toString() } }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps([[str(x) for x in c] for c in cases])], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
