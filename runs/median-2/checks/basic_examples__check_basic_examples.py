import json, os, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
for s, want_out, want_rc in [('1 3 2', '2\n', None), ('1 2 3 4', '2\n', None), ('9', '9\n', 0)]:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.stdout != want_out or (want_rc is not None and p.returncode != want_rc):
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'stdout': p.stdout, 'rc': p.returncode}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 3}))
