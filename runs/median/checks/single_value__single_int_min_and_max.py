import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

vals = [-2147483648, -2147483647, -1073741824, -1, 0, 1, 1073741824, 2147483646, 2147483647]
for x in vals:
    inp = f'{x}\n'.encode()
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    expected = f'{x}\n'.encode()
    if res.returncode != 0 or res.stdout != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'x': x, 'stdout': res.stdout.decode('latin1'), 'rc': res.returncode}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': vals}}))
