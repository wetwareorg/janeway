import json, os, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
for s, want in [('-3 0', ' -1\n'.strip() + '\n'), ('1 2', '1\n'), ('42abc', '42\n'), ('5 x 9', '5\n')]:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.stdout != want:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'stdout': p.stdout}})); sys.exit(0)
p = subprocess.run(['./prog'], input='foo', text=True, capture_output=True)
if p.returncode != 1 or p.stderr != 'median: no input\n':
    print(json.dumps({'verdict': 'fail', 'witness': {'input': 'foo', 'rc': p.returncode, 'stderr': p.stderr}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 5}))
