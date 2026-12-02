import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
let seed = 42;
function rand() {{ seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }}
const pool = [-Number.MAX_VALUE, -1e308, -100, -1, -0, 0, 1, 2, 5, 10, 100, 1e308, Number.MAX_VALUE];
for (let t = 0; t < 5000; t++) {{
  const n = 1 + (t % 8);
  const xs = [];
  for (let i = 0; i < n; i++) {{
    const a = pool[Math.floor(rand() * pool.length)];
    const b = pool[Math.floor(rand() * pool.length)];
    xs.push([a, b]);
  }}
  const out = merge(xs);
  for (let i = 0; i + 1 < out.length; i++) {{
    const [a1, b1] = out[i];
    const [a2, b2] = out[i + 1];
    if (!(a1 <= a2 && b1 <= a2)) {{
      console.log(JSON.stringify({{verdict: 'fail', witness: {{xs, out, index: i}}}}));
      process.exit(0);
    }}
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{trials: 5000}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
