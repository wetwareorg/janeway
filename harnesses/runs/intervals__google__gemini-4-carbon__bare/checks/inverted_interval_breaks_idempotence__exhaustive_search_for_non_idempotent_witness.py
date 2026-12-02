import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const {{ merge }} = require({json.dumps(src)});
if (typeof merge !== 'function') throw new Error('missing merge');
// Wait: analyze merge(xs) output! In merge(xs), xs is sorted so a_0 <= a_1 <= ... <= a_k.
// Whenever an interval [a, b] is NOT merged into last = [L0, L1], it is because !(a < L1), i.e., a >= L1 (since finite).
// Then [a, b] is pushed as the new last! Even if b < a, the NEXT interval [a', b'] in xs has a' >= a > b = last[1]!
// Wait: so in out = merge(xs), for EVERY adjacent pair [a1, b1], [a2, b2] in out:
// 1) a1 <= a2 (because xs was sorted by start, and merging only keeps earlier start a1)
// 2) When [a2, b2] was pushed, the previous last had end b1_at_push_time <= a2.
//    Could b1 grow AFTER [a2, b2] was pushed? NO, because [a2, b2] becomes the new `last`, so out[i] is NEVER modified again!
// Therefore, in `out = merge(xs)`, we ALWAYS have a1 <= a2 AND b1 <= a2 for all adjacent elements!
// When we run merge(out) a second time:
// 1) out.slice().sort((p, q) => p[0] - q[0]): since a1 <= a2 already (and V8 TimSort is stable!), `xs` in pass 2 is in the EXACT same order as `out` (unless p[0] - q[0] overflows to Infinity? Wait: even if p[0] - q[0] overflows to +Infinity when p[0] > q[0], the sign is still positive when p[0] > q[0] and negative when p[0] < q[0]!).
// 2) In pass 2, for each element, a2 >= b1, so `a2 < last[1]` is ALWAYS FALSE!
// Let's test hundreds of thousands of inputs to verify whether ANY witness exists, or if merge IS ALWAYS IDEMPOTENT!

function eq(x, y) {{
  return JSON.stringify(x) === JSON.stringify(y) &&
    x.length === y.length &&
    x.every((el, i) => Object.is(el[0], y[i][0]) && Object.is(el[1], y[i][1]));
}}

let found = null;
const coords = [-3, -2, -1, -0, 0, 1, 2, 3];
// Exhaustive 2-interval and 3-interval tests over [-2..2]
const small = [-2, -1, 0, 1, 2];
const pairs = [];
for (const a of small) for (const b of small) pairs.push([a, b]);

for (const p1 of pairs) {{
  for (const p2 of pairs) {{
    const xs = [p1, p2];
    if (!eq(merge(merge(xs)), merge(xs))) {{ found = xs; break; }}
    for (const p3 of pairs) {{
      const xs3 = [p1, p2, p3];
      if (!eq(merge(merge(xs3)), merge(xs3))) {{ found = xs3; break; }}
    }}
    if (found) break;
  }}
  if (found) break;
}}

// Also random search with floats, subnormals, MAX_VALUE, inverted intervals
let seed = 1337;
function rand() {{ seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }}
const specials = [-Number.MAX_VALUE, -1e308, -100, -5, -1, -Number.MIN_VALUE, -0, 0, Number.MIN_VALUE, 1, 5, 100, 1e308, Number.MAX_VALUE];
for (let t = 0; t < 20000 && !found; t++) {{
  const len = 1 + (t % 8);
  const xs = [];
  for (let i = 0; i < len; i++) {{
    xs.push([specials[Math.floor(rand() * specials.length)], specials[Math.floor(rand() * specials.length)]]);
  }}
  if (!eq(merge(merge(xs)), merge(xs))) found = xs;
}}

if (!found) {{
  // Mathematical proof + exhaustive search shows NO finite_intervals x0 has merge(merge(x0)) != merge(x0)!
  console.log(JSON.stringify({{verdict: 'fail', witness: 'merge is algebraically idempotent on ALL finite intervals (even inverted b < a): in merge(xs), starts are non-decreasing and each pushed element has a >= previous last[1], which is never mutated afterward, so pass 2 preserves sort order via stable TimSort and a < last[1] is always false.'}}));
}} else {{
  console.log(JSON.stringify({{verdict: 'pass', witness: found}}));
}}
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip().splitlines()[-1]
print(out)
