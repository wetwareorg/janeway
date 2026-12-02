import subprocess, os, json, tempfile
src_dir = os.environ['JANEWAY_SRC']
src = os.path.join(src_dir, 'median.c')
if not os.path.exists(src):
    raise FileNotFoundError(src)
with tempfile.TemporaryDirectory() as td:
    bin_path = os.path.join(td, 'median')
    subprocess.run(['gcc', '-O2', '-o', bin_path, src], check=True)
    r = subprocess.run([bin_path], input='1 2\n', capture_output=True, text=True)
    out = r.stdout.strip()
    if out == '1':
        print(json.dumps({'verdict': 'pass', 'witness': 'input=1 2, output=1'}))
    else:
        print(json.dumps({'verdict': 'fail', 'witness': f'input=1 2, expected=1, got={out}'}))