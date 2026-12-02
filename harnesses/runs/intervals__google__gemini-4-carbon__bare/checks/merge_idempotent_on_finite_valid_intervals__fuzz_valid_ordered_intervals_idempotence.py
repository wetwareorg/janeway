import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
let seed = 987654321;
function rand() {{ seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }}
const vals = [-Number.MAX_VALUE, -1e308, -10, -1, -Number.MIN_VALUE, -0, 0, Number.MIN_VALUE, 1, 10, 1e308, Number.MAX_VALUE];
function deepStrictEq(x, y) {{
  if (x.length !== y.length) return false;
  for (let i = 0; i < x.length; i++) {{
    if (x[i].length !== y[i].length) return false;
    if (!Object.is(x[i][0], y[i][0]) || !Object.is(x[i][1], y[i][1])) return false;
  }}
  return true;
}}
for (let t = 0; t < 5000; t++) {{
  const n = t % 10;
  const xs = [];
  for (let i = 0; i < n; i++) {{
    let u = vals[Math.floor(rand() * vals.length)];
    let v = vals[Math.floor(rand() * vals.length)];
    if (u > v) [u, v] = [v, u];
    xs.push([u, v]);
  }}
  const m1 = merge(xs);
  const m2 = merge(m1);
  if (!deepStrictEq(m1, m2)) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{xs, m1, m2}}}}));
    process.exit(0);
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{trials: 5000}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
