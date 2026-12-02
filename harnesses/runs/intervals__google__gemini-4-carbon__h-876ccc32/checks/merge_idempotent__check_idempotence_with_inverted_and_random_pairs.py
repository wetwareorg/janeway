import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
batches = [
    [],
    [[5, 1]],
    [[1, 10], [2, -5], [3, 8]],
    [[0, -10], [0, 5], [0, -1]],
    [[-2**31, 2**31 - 1], [0, -2**31], [10, -10]],
]
for _ in range(300):
    n = rng.randint(1, 12)
    batches.append([[rng.randint(-10, 10), rng.randint(-10, 10)] for _ in range(n)])
js = r'''
const path = require("path");
const { merge } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const batches = JSON.parse(process.argv[1]);
function eq(a, b) {
  return Array.isArray(a) && Array.isArray(b) && a.length === b.length &&
    a.every((p, i) => p.length === 2 && b[i].length === 2 && Object.is(p[0], b[i][0]) && Object.is(p[1], b[i][1]));
}
let tried = 0;
for (const x of batches) {
  const m1 = merge(x);
  const m2 = merge(m1);
  tried++;
  if (!eq(m1, m2)) {
    console.log(JSON.stringify({ verdict: "fail", witness: { x, m1, m2 } }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(batches)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
