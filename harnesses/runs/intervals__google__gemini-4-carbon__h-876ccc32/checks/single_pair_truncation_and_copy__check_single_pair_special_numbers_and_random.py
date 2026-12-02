import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
rand_pairs = [[rng.randint(-2**31, 2**31 - 1), rng.randint(-2**31, 2**31 - 1), "extra_\u2603"] for _ in range(250)]
js = r'''
const path = require("path");
const { merge } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const specials = [
  [NaN, 1, "x"], [1, NaN, null], [NaN, NaN, {}], [-0, 0, 99], [0, -0, "\u00e9"],
  [-Infinity, Infinity, 3], [-(2**31), 2**31 - 1, []]
];
const rand = JSON.parse(process.argv[1]);
const all = specials.concat(rand);
function samePair(p, a, b) {
  return Array.isArray(p) && p.length === 2 && Object.is(p[0], a) && Object.is(p[1], b);
}
let tried = 0;
for (const [a, b, c] of all) {
  const in2 = [[a, b]];
  const out2 = merge(in2);
  tried++;
  if (!Array.isArray(out2) || out2 === in2 || out2.length !== 1 || out2[0] === in2[0] || !samePair(out2[0], a, b)) {
    console.log(JSON.stringify({ verdict: "fail", witness: { kind: "pair", a: String(a), b: String(b), out: String(out2) } }));
    process.exit(0);
  }
  const in3 = [[a, b, c]];
  const out3 = merge(in3);
  tried++;
  if (!Array.isArray(out3) || out3 === in3 || out3.length !== 1 || out3[0] === in3[0] || !samePair(out3[0], a, b)) {
    console.log(JSON.stringify({ verdict: "fail", witness: { kind: "triple", a: String(a), b: String(b), out: String(out3) } }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: tried }));
'''
p = subprocess.run(["node", "-e", js, json.dumps(rand_pairs)], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
