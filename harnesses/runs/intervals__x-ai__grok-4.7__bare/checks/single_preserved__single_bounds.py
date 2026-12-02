import os, json, subprocess, sys
cases = [[0, 0], [-5, -1], [3, -4], [9007199254740992, 9007199254740992], [-9007199254740992, 1]]
js = """
const path = require('path');
const {merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const cases = JSON.parse(process.env.CASES);
const out = cases.map(iv => merge([iv]));
process.stdout.write(JSON.stringify(out));
"""
env = os.environ.copy()
env['CASES'] = json.dumps(cases)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
bad = []
for iv, m in zip(cases, got):
    if m != [iv]:
        bad.append({'in': iv, 'out': m})
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad[0]}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': cases[:3]}))
