import os, json, subprocess, sys
pairs = [(0, 1), (-4, -1), (5, 9), (9007199254740992, 9007199254740994)]
cases = []
for a, b in pairs:
    cases.append([[a, a], [a, b]])
    cases.append([[a, b], [a, a]])
js = """
const path = require('path');
const {merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const cases = JSON.parse(process.env.CASES);
process.stdout.write(JSON.stringify(cases.map(iv => merge(iv).length)));
"""
env = os.environ.copy()
env['CASES'] = json.dumps(cases)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
lens = json.loads(p.stdout)
bad = None
for i, (a, b) in enumerate(pairs):
    if not (a < b) or lens[2 * i] != 2 or lens[2 * i + 1] != 1:
        bad = {'x0': a, 'x1': b, 'point_first_len': lens[2 * i], 'span_first_len': lens[2 * i + 1]}
        break
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'lens': lens}}))
