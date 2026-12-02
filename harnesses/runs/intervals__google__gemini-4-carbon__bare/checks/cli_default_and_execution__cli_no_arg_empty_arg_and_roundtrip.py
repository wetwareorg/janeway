import os, subprocess, json
src = os.path.join(os.environ['JANEWAY_SRC'], 'intervals.js')
if not os.path.exists(src):
    raise FileNotFoundError(src)

out_no_arg = subprocess.check_output(['node', src], text=True)
out_empty = subprocess.check_output(['node', src, ''], text=True)

if out_no_arg.rstrip('\r\n') != '[]' or out_empty.rstrip('\r\n') != '[]':
    print(json.dumps({'verdict': 'fail', 'witness': {'no_arg': out_no_arg, 'empty': out_empty}}))
    raise SystemExit(0)

test_inputs = [
    [],
    [[1, 3], [2, 6], [8, 10]],
    [[-0.0, 5], [1, 3]],
    [[5, 1], [2, 10]],
    [[-1e308, 1e308], [0, 1]]
]

for x0 in test_inputs:
    js = f'''
    const {{ merge }} = require({json.dumps(src)});
    const x0 = {json.dumps(x0)};
    console.log(JSON.stringify({{arg: JSON.stringify(x0), exp: JSON.stringify(merge(x0))}}));
    '''
    info = json.loads(subprocess.check_output(['node', '-e', js], text=True).strip())
    cli_out = subprocess.check_output(['node', src, info['arg']], text=True).rstrip('\r\n')
    if cli_out != info['exp']:
        print(json.dumps({'verdict': 'fail', 'witness': {'x0': x0, 'cli_out': cli_out, 'exp': info['exp']}}))
        raise SystemExit(0)

# Also specifically test x0 containing -0 inside JS where x0 has -0 in memory before JSON.stringify
js_neg_zero = f'''
const {{ execFileSync }} = require('child_process');
const {{ merge }} = require({json.dumps(src)});
const x0 = [[-0, 2], [1, 3]];
const arg = JSON.stringify(x0); // "[[0,2],[1,3]]"
const exp = JSON.stringify(merge(x0)); // JSON.stringify([-0, 3]) -> "[[0,3]]"
const cli = execFileSync(process.execPath, [{json.dumps(src)}, arg], {{encoding: 'utf8'}}).trim();
if (cli !== exp) {{
  console.log(JSON.stringify({{verdict: 'fail', witness: {{cli, exp}}}}));
}} else {{
  console.log(JSON.stringify({{verdict: 'pass', witness: {{no_arg: {json.dumps(out_no_arg.strip())}, empty: {json.dumps(out_empty.strip())}, sample: cli}}}}));
}}
'''
print(subprocess.check_output(['node', '-e', js_neg_zero], text=True).strip().splitlines()[-1])
