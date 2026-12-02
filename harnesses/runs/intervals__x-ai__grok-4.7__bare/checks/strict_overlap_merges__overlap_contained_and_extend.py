import os, json, subprocess, sys
cases = [
    [[0, 5], [0, 1]],
    [[0, 5], [4, 4]],
    [[-10, -1], [-3, 8]],
    [[1, 3], [2, 2]],
    [[0, 10], [9, -100]],
    [[0, 9007199254740992], [1, 2]],
]
js = """
const path = require('path');
const {merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const cases = JSON.parse(process.env.CASES);
process.stdout.write(JSON.stringify(cases.map(iv => merge(iv))));
"""
env = os.environ.copy()
env['CASES'] = json.dumps(cases)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
bad = None
for iv, m in zip(cases, got):
    x0, x1 = iv[0]
    x2, x3 = iv[1]
    exp = [[x0, max(x1, x3)]]
    if not (x0 <= x2 < x1) or m != exp:
        bad = {'in': iv, 'out': m, 'exp': exp}
        break
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': cases[0]}))
