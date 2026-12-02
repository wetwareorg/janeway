import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
batches = [[], [[0, 0]], [[-2**31, 2**31 - 1], [-5, 10], [-10, 0]]]
for _ in range(250):
    n = rng.randint(0, 15)
    batches.append([[rng.randint(-50, 50), rng.randint(-50, 50)] for _ in range(n)])
js = r'''
const path = require("path");
const { merge } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const batches = JSON.parse(process.argv[1]);
batches.push([[-0, 0], [-1, 1]]);
let count = 0;
for (const arr of batches) {
  const snap = arr.map(p => [p[0], p[1]]);
  for (const p of arr) Object.freeze(p);
  Object.freeze(arr);
  try {
    const res = merge(arr);
    if (res.length > 0) { res[0][0] = 999999; res.push([1, 2]); }
  } catch (e) {
    console.log(JSON.stringify({ verdict: "fail", witness: { input: snap, error: String(e) } }));
    process.exit(0);
  }
  if (arr.length !== snap.length || arr.some((p, i) => p.length !== 2 || !Object.is(p[0], snap[i][0]) || !Object.is(p[1], snap[i][1]))) {
    console.log(JSON.stringify({ verdict: "fail", witness: { before: snap, after: arr } }));
    process.exit(0);
  }
  count++;
}
console.log(JSON.stringify({ verdict: "pass", witness: count }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(batches)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
