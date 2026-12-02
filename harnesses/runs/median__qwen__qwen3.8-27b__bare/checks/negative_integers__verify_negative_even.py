import subprocess, os, json, tempfile
src_dir = os.environ['JANEWAY_SRC']
src = os.path.join(src_dir, 'median.c')
if not os.path.exists(src):
    raise FileNotFoundError(src)
with tempfile.TemporaryDirectory() as td:
    bin_path = os.path.join(td, 'median')
    subprocess.run(['gcc', '-O2', '-o', bin_path, src], check=True)
    r = subprocess.run([bin_path], input='-3 -1\n', capture_output=True, text=True)
    out = r.stdout.strip()
    expected = (-3 + -1) // 2  # Python floor division = -2, C truncation = -2 here
    # C: -4/2 = -2 exactly, no truncation issue
    if out == '-2':
        print(json.dumps({'verdict': 'pass', 'witness': 'input=-3 -1, output=-2'}))
    else:
        print(json.dumps({'verdict': 'fail', 'witness': f'input=-3 -1, expected=-2, got={out}'}))