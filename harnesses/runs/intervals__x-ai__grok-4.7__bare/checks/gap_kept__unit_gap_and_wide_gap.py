import os, json, subprocess, sys
pairs = [(0, 1, 2, 2), (-8, -8, -7, 0), (5, 5, 6, 100), (0, 9007199254740992, 9007199254740994, 9007199254740994)]
intervals = [[[a, b], [c, d]] for a, b, c, d in pairs]
js = """
const path = require('path');
const {merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const cases = JSON.parse(process.env.CASES);
process.stdout.write(JSON.stringify(cases.map(iv => merge(iv))));
"""
env = os.environ.copy()
env['CASES'] = json.dumps(intervals)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
bad = None
for (a, b, c, d), m in zip(pairs, got):
    exp = [[a, b], [c, d]]
    if not (a <= b < c <= d) or m != exp:
        bad = {'in': exp, 'out': m}
        break
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': intervals[0]}))
