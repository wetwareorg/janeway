import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
const inputs = [
  [[5, 10], [1, 6], [2, 12], [0, 3]],
  [[1, 2], [1, 5], [1, 3]],
  [[-10, 10], [-5, 5]],
  []
];
for (const arr of inputs) {{
  const snap = JSON.stringify(arr);
  for (const el of arr) Object.freeze(el);
  Object.freeze(arr);
  try {{
    const out = merge(arr);
    // Mutate output to verify it isn't aliasing input elements
    if (out.length > 0) out[0][1] = 999999;
  }} catch (e) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{input: JSON.parse(snap), error: String(e)}}}}));
    process.exit(0);
  }}
  if (JSON.stringify(arr) !== snap) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{before: JSON.parse(snap), after: arr}}}}));
    process.exit(0);
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{tested: inputs.length}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
