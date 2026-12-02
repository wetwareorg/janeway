import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
let seed = 123456789;
function rand() {{ seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }}
const specials = [-Number.MAX_VALUE, -1e308, -1e100, -1, -Number.MIN_VALUE, -0, 0, Number.MIN_VALUE, 1, 1e100, 1e308, Number.MAX_VALUE];
let count = 0;
for (const a of specials) {{
  for (const b of specials) {{
    for (const c of specials) {{
      for (const d of specials) {{
        if (a <= c && c < b) {{
          count++;
          const got = merge([[a, b], [c, d]]);
          const m = Math.max(b, d);
          if (got.length !== 1 || got[0][0] !== a || got[0][1] !== m) {{
            console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, c, d, got, expected: [[a, m]]}}}}));
            process.exit(0);
          }}
        }}
      }}
    }}
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{checked: count}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
