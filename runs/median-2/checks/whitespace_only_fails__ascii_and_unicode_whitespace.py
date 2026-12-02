import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

samples = [
    '',
    ' ',
    '\n',
    '\t\r\n\v\f ',
    ' ' * 100000,
    '\u00a0',
    '\u2003\u3000\n',
]

for s in samples:
    p = subprocess.run(['./median'], input=s.encode('utf-8'), capture_output=True, timeout=5)
    if p.returncode != 1 or p.stderr != b'median: no input\n' or p.stdout != b'':
        print(json.dumps({'verdict': 'fail', 'witness': {'len': len(s), 'sample': repr(s[:20]), 'rc': p.returncode, 'out': repr(p.stdout), 'err': repr(p.stderr)}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(samples)}}))
