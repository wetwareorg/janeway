import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
const cases = [
  [0, 5, -0, 3],
  [-0, 5, 0, 3],
  [1, 5, 2, -0],
  [-0, 2, 0, -0],
  [-Number.MAX_VALUE, 10, Number.MAX_VALUE - 1e292, Number.MAX_VALUE],
  [-1e308, 1e308, 1e307, -1e308],
  [1, 10, 1, -100],
  [0, 1e-323, 0, -0]
];
for (const [a, b, c, d] of cases) {{
  if (!(a <= c && c < b)) continue;
  const got = merge([[a, b], [c, d]]);
  const exp = [[a, Math.max(b, d)]];
  const same = got.length === 1 && got[0].length === 2 &&
    got[0][0] === exp[0][0] && got[0][1] === exp[0][1] &&
    Object.is(got[0][0], exp[0][0]) && Object.is(got[0][1], exp[0][1]);
  const looseSame = JSON.stringify(got) === JSON.stringify(exp) && got[0][0] === exp[0][0] && got[0][1] === exp[0][1];
  if (!same) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{input: [a, b, c, d], got, exp, looseSame}}}}));
    process.exit(0);
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{tested: cases.length}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
