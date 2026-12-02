import os, json, subprocess, sys
js = """
const path = require('path');
const {merge, total} = require(path.join(process.env.JANEWAY_SRC, 'intervals.js'));
const m = merge([]);
const t = total([]);
process.stdout.write(JSON.stringify({m, t, frozen: merge([]).length}));
"""
p = subprocess.run(['node', '-e', js], capture_output=True, text=True, env=os.environ.copy())
if p.returncode != 0:
    sys.stderr.write(p.stderr or '')
    sys.exit(1)
got = json.loads(p.stdout)
if got['m'] != [] or got['t'] != 0:
    print(json.dumps({'verdict': 'fail', 'witness': got}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': got}))
