import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

tests = [
    b'', b' ', b'\t\n\r\v\f', b'abc', b'+', b'-', b'+a', b'-b',
    b'.5', b',1', b'nan', b'inf', b'\x00123', 'é12'.encode('utf-8'),
    b'   +   ', b'--1', b'++1'
]

for data in tests:
    p = subprocess.run(['./median'], input=data, capture_output=True, timeout=2)
    if p.returncode != 1 or p.stdout != b'' or p.stderr != b'median: no input\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': repr(data), 'rc': p.returncode, 'out': repr(p.stdout), 'err': repr(p.stderr)}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(tests)}}))
