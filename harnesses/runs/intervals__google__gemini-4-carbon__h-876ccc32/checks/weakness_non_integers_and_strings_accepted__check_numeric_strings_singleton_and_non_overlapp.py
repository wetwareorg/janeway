import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
singles = [["0", "0"], ["-10", "20"], ["1.5", "3.25"], ["1e2", "2e2"], ["-2147483648", "2147483647"]]
for _ in range(250):
    singles.append([str(rng.randint(-1000, 1000)), str(rng.randint(-1000, 1000))])
js = r'''
const path = require("path");
const { merge, total } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const singles = JSON.parse(process.argv[1]);
let tried = 0;
for (const [a, b] of singles) {
  const m = merge([[a, b]]);
  const t = total([[a, b]]);
  tried++;
  if (m.length !== 1 || m[0][0] !== a || m[0][1] !== b || typeof m[0][0] !== "string" || typeof m[0][1] !== "string" || typeof t !== "number") {
    console.log(JSON.stringify({ verdict: "fail", witness: { kind: "singleton", input: [[a, b]], merge: m, total: t } }));
    process.exit(0);
  }
}
const nonOverlapStrings = [["2", "6"], ["10", "12"]];
const mMulti = merge(nonOverlapStrings);
tried++;
if (mMulti.length !== 2 || mMulti.some(p => typeof p[0] !== "string" || typeof p[1] !== "string")) {
  console.log(JSON.stringify({ verdict: "fail", witness: { kind: "non_overlapping_strings", input: nonOverlapStrings, got: mMulti } }));
  process.exit(0);
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(singles)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
