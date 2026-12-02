import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
const extras = [null, undefined, 'extra', {{k: 1}}, [1, 2], NaN, Infinity];
for (const x2 of extras) {{
  const inp = [1, 5, x2];
  const out = merge([inp]);
  if (!Array.isArray(out) || out.length !== 1 || !Array.isArray(out[0]) || out[0].length !== 2 || out[0] === inp || out[0][0] !== 1 || out[0][1] !== 5) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{inp_len: inp.length, out}}}}));
    process.exit(0);
  }}
}}
const multi = [[1, 4, 'a', 'b'], [2, 6, 'c'], [10, 12, 'd', 'e', 'f']];
const out2 = merge(multi);
for (const el of out2) {{
  if (!Array.isArray(el) || el.length !== 2 || multi.includes(el)) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{out2}}}}));
    process.exit(0);
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{checked: extras.length + 1}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
