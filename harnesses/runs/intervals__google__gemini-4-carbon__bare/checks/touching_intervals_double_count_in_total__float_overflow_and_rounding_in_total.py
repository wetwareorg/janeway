import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ total }} = require({json.dumps(src)});
if (typeof total !== 'function') throw new Error('missing total');
const cases = [
  [-Number.MAX_VALUE, 0, Number.MAX_VALUE],
  [-1e308, 1e308, 1e308],
  [0, 9007199254740992, 9007199254740993],
  [-0, 0, 0],
  [0.1, 0.2, 0.3],
  [-1e-16, 0, 1e16],
  [-1e16, 0, 1e-16]
];
for (const [a, b, c] of cases) {{
  if (!(a <= b && b <= c)) continue;
  const got = total([[a, b], [b, c]]);
  const jsExpr = (b - a + 1) + (c - b + 1);
  // Also check exact rational/BigInt math for integer cases
  let mathMismatch = false;
  if (Number.isInteger(a) && Number.isInteger(b) && Number.isInteger(c) && Math.abs(a) < 1e20 && Math.abs(c) < 1e20) {{
    const exact = (BigInt(b) - BigInt(a) + 1n) + (BigInt(c) - BigInt(b) + 1n);
    if (!Number.isFinite(got) || BigInt(Math.trunc(got)) !== exact || got !== Number(exact)) {{
      console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, c, got, exact: exact.toString()}}}}));
      process.exit(0);
    }}
  }}
  if (!Object.is(got, jsExpr) || Number.isNaN(got)) {{
    console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, c, got, jsExpr}}}}));
    process.exit(0);
  }}
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{tested: cases.length}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
