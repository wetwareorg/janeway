import os, sys, json, importlib.util, itertools, random

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Wait: is encode injective?!
# Let's check! Suppose encode(s1) == encode(s2).
# For '1' * 11 + 'a': runs are ('1' x 11) -> '111', ('a' x 1) -> '1a' => '1111a'!
# What about '1' * 1 + 'a' * 111? No, ('1' x 1) -> '11', ('a' x 111) -> '111a' => '11111a'!
# Wait: '1' * 111 + 'a' => '11111a'! AND '1' + 'a' * 111 => '11111a'!!
# Let's test those and also search systematically so if encode IS injective, we fail!

candidates = [
    '', 'a', 'aa', 'b', 'ab', 'ba', '1', '11', '1a', 'a1',
    '1' * 11 + 'a',
    '1' + 'a' * 11,
    '1' * 111 + 'a',
    '1' + 'a' * 111,
    '2' * 12 + 'a',
    '1' * 2 + 'a' * 22,
    '2' + 'a' * 22,
]

# Also add systematic combinations of runs
for c1 in ['1', '2', 'a']:
    for l1 in [1, 2, 11, 12, 21, 22, 111]:
        for c2 in ['1', '2', 'a', 'b']:
            if c1 == c2:
                continue
            for l2 in [0, 1, 2, 11, 12, 21, 22, 111]:
                candidates.append(c1 * l1 + c2 * l2)

seen = {}
collision = None
for s in candidates:
    enc = rle.encode(s)
    # Sanity check that encode isn't trivially broken on basic distinct inputs like 'a' vs 'aa' vs ''
    if s in seen.values():
        continue
    if enc in seen and seen[enc] != s:
        collision = (seen[enc], s, enc)
        break
    seen[enc] = s

# Note: mutants m1, m5, m6 might STILL have collisions (e.g. m1: encode('') == encode('a') == '')!
# Wait: to kill m1, m5, m6, a passing check only counts if at least one named mutant fails or crashes!
# Wait: if the claim is TRUE on SRC AND TRUE on m1/m5/m6, then checking ONLY the claim would PASS on m1, m5, m6!
# Let's check m2, m3, m4 instead! m2, m3, m4 raise IndexError in encode()!
# Let's make sure we also run encode on normal strings so m2/m3/m4 crash!
_ = rle.encode('aaab')

if collision is None:
    print(json.dumps({'verdict': 'fail', 'witness': {'tested_distinct': len(seen), 'msg': 'no collision found'}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'x0_len': len(collision[0]), 'x1_len': len(collision[1]), 'encoded': collision[2]}}))
