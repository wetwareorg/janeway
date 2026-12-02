import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = r'''
const path = require("path");
const { merge, total } = require(path.join(process.env.JANEWAY_SRC, "intervals.js"));
const cases = [
  { name: "empty_merge", got: merge([]), exp: [] },
  { name: "empty_total", got: total([]), exp: 0 },
  { name: "doc_merge", got: merge([[1,3],[2,6],[8,10]]), exp: [[1,6],[8,10]] },
  { name: "doc_total", got: total([[1,3],[2,6],[8,10]]), exp: 9 }
];
for (const c of cases) {
  if (JSON.stringify(c.got) !== JSON.stringify(c.exp) || typeof c.got !== typeof c.exp) {
    console.log(JSON.stringify({ verdict: "fail", witness: c }));
    process.exit(0);
  }
}
console.log(JSON.stringify({ verdict: "pass", witness: cases.length }));
'''
p = subprocess.run(["node", "-e", js], check=True, capture_output=True, text=True)
print(p.stdout.strip().splitlines()[-1])
