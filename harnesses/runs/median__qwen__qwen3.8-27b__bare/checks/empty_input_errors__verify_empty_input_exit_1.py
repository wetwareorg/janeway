import subprocess, os, json, tempfile
src_dir = os.environ['JANEWAY_SRC']
src = os.path.join(src_dir, 'median.c')
if not os.path.exists(src):
    raise FileNotFoundError(src)
with tempfile.TemporaryDirectory() as td:
    bin_path = os.path.join(td, 'median')
    subprocess.run(['gcc', '-O2', '-o', bin_path, src], check=True)
    r = subprocess.run([bin_path], input='', capture_output=True, text=True)
    if r.returncode == 1 and r.stderr.strip():
        print(json.dumps({'verdict': 'pass', 'witness': f'exit={r.returncode}, stderr={r.stderr.strip()!r}'}))
    else:
        print(json.dumps({'verdict': 'fail', 'witness': f'exit={r.returncode}, stderr={r.stderr.strip()!r}'}))