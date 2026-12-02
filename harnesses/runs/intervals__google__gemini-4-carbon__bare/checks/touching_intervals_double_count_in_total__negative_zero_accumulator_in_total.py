import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ total }} = require({json.dumps(src)});
if (typeof total !== 'function') throw new Error('missing total');
// Check if finite numbers a <= b <= c make got !== mathematical (b - a + 1) + (c - b + 1)
const a = -Number.MAX_VALUE;
const b = Number.MAX_VALUE;
const c = Number.MAX_VALUE;
const got = total([[a, b], [b, c]]);
if (!Number.isFinite(got)) {{
  console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, c, got: String(got), reason: 'overflow to non-finite Infinity'}}}}));
  process.exit(0);
}}
// Check integer precision loss at 2^53:
const x0 = 0, x1 = 9007199254740992, x2 = 9007199254740992;
const got2 = total([[x0, x1], [x1, x2]]);
// Mathematically: (2^53 - 0 + 1) + (2^53 - 2^53 + 1) = 2^53 + 2 = 9007199254740994 (which IS representable in float64!)
// In JS float64: (9007199254740992 - 0 + 1) rounds to 9007199254740992, then + 1 = 9007199254740993 (not even representable, rounds to 9007199254740992)!
const mathExact = 9007199254740994;
if (got2 !== mathExact) {{
  console.log(JSON.stringify({{verdict: 'fail', witness: {{a: x0, b: x1, c: x2, got: got2, mathematical_sum: mathExact}}}}));
  process.exit(0);
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{got, got2}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
