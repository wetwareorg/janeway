import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
MAX_SAFE = 2**53 - 1
cases = [
    [0, 0, 0],
    [-1, -1, 5],
    [-2**31, 0, 2**31 - 1],
    [-MAX_SAFE, 0, MAX_SAFE],
    [-MAX_SAFE, -1, MAX_SAFE - 1],
    [-MAX_SAFE + 1, 0, MAX_SAFE],
    [-(2**52), 0, MAX_SAFE],
]
for _ in range(250):
    vals = sorted(rng.randint(-10**9, 10**9) for _ in range(3))
    cases.append(vals)
js = r'''
const path = require("path");
const { merge, total } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const cases = JSON.parse(process.argv[1]).map(t => t.map(Number));
let tried = 0;
for (const [a, b, c] of cases) {
  if (!(Number.isSafeInteger(a) && Number.isSafeInteger(b) && Number.isSafeInteger(c) && a <= b && b <= c)) continue;
  const inp = [[a, b], [b, c]];
  const m = merge(inp);
  const t = total(inp);
  const exactTotal = BigInt(c) - BigInt(a) + 2n;
  tried++;
  const mergeOk = m.length === 2 && m[0][0] === a && m[0][1] === b && m[1][0] === b && m[1][1] === c;
  const totalOk = Number.isInteger(t) && BigInt(t) === exactTotal;
  if (!mergeOk || !totalOk) {
    console.log(JSON.stringify({ verdict: "fail", witness: { a, b, c, merge: m, total: t, exactTotal: exactTotal.toString() } }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps([[str(x) for x in c] for c in cases])], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
