import os, json, subprocess, sys
x0, x1, x2, x3 = 0, 9007199254740992, 9007199254740994, 9007199254740994
iv = [[x0, x1], [x2, x3]]
expected = (x1 - x0 + 1) + (x3 - x2 + 1)
js = """
const path = require('path');
const {total, merge} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const iv = JSON.parse(process.env.IV);
process.stdout.write(JSON.stringify({t: total(iv), m: merge(iv)}));
"""
env = os.environ.copy()
env['IV'] = json.dumps(iv)
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=env)
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
if got['t'] != expected:
    print(json.dumps({'verdict': 'fail', 'witness': {'in': iv, 'total': got['t'], 'expected': expected, 'merge': got['m']}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'in': iv, 'total': got['t']}}))
