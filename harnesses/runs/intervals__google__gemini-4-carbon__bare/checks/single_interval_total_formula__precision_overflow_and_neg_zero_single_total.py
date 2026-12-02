import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ total }} = require({json.dumps(src)});
if (typeof total !== 'function') throw new Error('missing total');
// Case 1: JS expression b - a + 1 produces -0 when b - a === -1 and rounding? Wait: (-1) + 1 === +0 in IEEE 754.
// What about overflow: a = -Number.MAX_VALUE, b = Number.MAX_VALUE -> b - a + 1 === Infinity (not finite!)
const ovf = total([[-Number.MAX_VALUE, Number.MAX_VALUE]]);
if (!Number.isFinite(ovf)) {{
  console.log(JSON.stringify({{verdict: 'fail', witness: {{a: -Number.MAX_VALUE, b: Number.MAX_VALUE, got: String(ovf), reason: 'overflows to Infinity instead of finite b - a + 1'}}}}));
  process.exit(0);
}}
// Case 2: Mathematical b - a + 1 vs IEEE-754 float: a = 0, b = 9007199254740992 (2^53).
// Mathematically b - a + 1 = 9007199254740993. What about a = -1, b = 9007199254740992 (2^53)?
// Mathematically: 2^53 - (-1) + 1 = 2^53 + 2 = 9007199254740994 (EXACTLY representable in IEEE-754 float64!).
// In JS: (9007199254740992 - (-1)) rounds to 9007199254740992, then + 1 rounds to 9007199254740992!
const a = -1, b = 9007199254740992;
const got = total([[a, b]]);
const exact = Number(BigInt(b) - BigInt(a) + 1n); // 9007199254740994
if (got !== exact) {{
  console.log(JSON.stringify({{verdict: 'fail', witness: {{a, b, got, exact_mathematical_result: exact}}}}));
  process.exit(0);
}}
console.log(JSON.stringify({{verdict: 'pass', witness: {{got}}}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
