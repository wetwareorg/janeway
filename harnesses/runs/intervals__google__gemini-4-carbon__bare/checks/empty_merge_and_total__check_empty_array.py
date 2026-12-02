import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)
js = f'''
const m = require({json.dumps(src)});
if (typeof m.merge !== 'function' || typeof m.total !== 'function') throw new Error('missing exports');
const r1 = m.merge([]);
const r2 = m.total([]);
const ok = Array.isArray(r1) && r1.length === 0 && r2 === 0 && Object.is(r2, 0);
console.log(JSON.stringify({{ok, r1, r2}}));
'''
out = subprocess.check_output(['node', '-e', js], text=True).strip()
res = json.loads(out)
if not res['ok']:
    print(json.dumps({'verdict': 'fail', 'witness': res}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': res}))
