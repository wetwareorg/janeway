import os, json, subprocess, sys
pairs = [(0, 0, 0), (-5, -2, 4), (1, 5, 5), (1, 5, 9), (9007199254740992, 9007199254740992, 9007199254740994)]
intervals = [[[a, b], [b, c]] for a, b, c in pairs]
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
for (a, b, c), m in zip(pairs, got):
    if not (a <= b <= c) or len(m) != 2 or m[0][1] != b or m[1][0] != b:
        bad = {'in': [[a, b], [b, c]], 'out': m}
        break
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': intervals[0]}))
