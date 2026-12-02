import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
batches = [
    [],
    [[0, 0]],
    [[5, 5], [5, 5], [5, 6], [6, 6]],
    [[1.7e308, 1.79e308], [-1.79e308, -1.7e308], [0, 0], [-1.79e308, 1.79e308]],
    [[2**31 - 1, 2**31 - 1], [-(2**31), -(2**31)], [-(2**31), 0], [0, 2**31 - 1]],
]
for _ in range(250):
    n = rng.randint(0, 30)
    arr = []
    for _ in range(n):
        x = rng.randint(-20, 20)
        y = rng.randint(-20, 20)
        arr.append([min(x, y), max(x, y)])
    batches.append(arr)
js = r'''
const path = require("path");
const { merge } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const batches = JSON.parse(process.argv[1]);
let tried = 0;
for (const inp of batches) {
  const out = merge(inp);
  tried++;
  for (let i = 0; i < out.length; i++) {
    if (!(out[i][0] <= out[i][1])) {
      console.log(JSON.stringify({ verdict: "fail", witness: { inp, out, badIndex: i } }));
      process.exit(0);
    }
    if (i + 1 < out.length && !(out[i][1] <= out[i + 1][0] && out[i][0] <= out[i + 1][0])) {
      console.log(JSON.stringify({ verdict: "fail", witness: { inp, out, adjIndex: i } }));
      process.exit(0);
    }
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(batches)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
