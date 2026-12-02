import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
const vals = [-Number.MAX_VALUE, -1e308, -1, -Number.MIN_VALUE, -0, 0, Number.MIN_VALUE, 1, 1e308, Number.MAX_VALUE];
let checked = 0;
for (const a of vals) {{
  for (const b of vals) {{
    for (const c of vals) {{
      if (a <= b && b <= c) {{
        checked++;
        const got = merge([[a, b], [b, c]]);
        if (!Array.isArray(got) || got.length !== 2) {{
          console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, c, got}}}}));
          process.exit(0);
        }}
      }}
    }}
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{checked}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
