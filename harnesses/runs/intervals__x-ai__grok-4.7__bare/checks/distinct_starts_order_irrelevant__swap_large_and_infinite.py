import os, json, subprocess, sys
pairs = [
    [[0, 1], [2, 3]],
    [[0, 10], [1, 2]],
    [[-5, -1], [0, 0]],
    [[-1e308, -1e308], [1e308, 1e308]],
    [[0, 5], [1e308, 1e308]],
    [[9007199254740992, 9007199254740992], [9007199254740994, 9007199254740996]],
]
js = """
const path = require('path');
const {merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const cases = JSON.parse(process.env.CASES);
const out = cases.map(iv => [merge(iv), merge([iv[1], iv[0]])]);
process.stdout.write(JSON.stringify(out));
"""
env = os.environ.copy()
env['CASES'] = json.dumps(pairs)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
bad = None
for iv, (a, b) in zip(pairs, got):
    if not (iv[0][0] < iv[1][0]) or a != b:
        bad = {'in': iv, 'ab': a, 'ba': b}
        break
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': pairs[3]}))
