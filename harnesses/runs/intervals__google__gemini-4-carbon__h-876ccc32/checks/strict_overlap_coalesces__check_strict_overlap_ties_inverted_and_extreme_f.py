import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
rand_cases = []
for _ in range(250):
    a = rng.uniform(-1e6, 1e6)
    c = a if rng.random() < 0.25 else a + rng.uniform(0, 1e5)
    b = c + rng.uniform(1e-9, 1e5)
    d = rng.uniform(-1e6, 1e6)
    rand_cases.append([a, b, c, d])
js = r'''
const path = require("path");
const { merge } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const cases = [
  [-1.7e308, 1.7e308, 1.6e308, -1.7e308],
  [-1e308, 0, -0.5e308, -1e308],
  [0, 5, 0, -100],
  [-0, 1, 0, -5],
  [0, 1, -0, 2],
  [-(2**31), 2**31 - 1, 0, -(2**31)]
].concat(JSON.parse(process.argv[1]));
let tried = 0;
for (const [a, b, c, d] of cases) {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(c) && Number.isFinite(d) && a <= c && c < b)) continue;
  const got = merge([[a, b], [c, d]]);
  const exp = [[a, Math.max(b, d)]];
  tried++;
  if (got.length !== 1 || got[0][0] !== exp[0][0] || got[0][1] !== exp[0][1]) {
    console.log(JSON.stringify({ verdict: "fail", witness: { input: [[a, b], [c, d]], got, exp } }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(rand_cases)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
