import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

cases = [b'', b' \n\t ', b'xyz', b'-', b'+', b'--1', b'nan', b'inf 1 2']
for c in cases:
    p = subprocess.run(['./median'], input=c, capture_output=True, timeout=5)
    if p.stdout != b'':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': c.decode('latin1'), 'stdout': p.stdout.decode('latin1')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
