import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

p = subprocess.run(['./median'], input=b'-3 -2', capture_output=True, timeout=2)
if p.stdout != b'-2\n' or p.returncode != 0:
    print(json.dumps({'verdict': 'fail', 'witness': {'out': p.stdout.decode('utf-8', 'replace'), 'rc': p.returncode}}))
    raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'input': '-3 -2', 'out': '-2\n', 'rc': 0}}))
