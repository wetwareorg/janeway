import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

seps = [' ', '\t', '\n', '\r', '\x0b', '\x0c', ' \t\r\n ']
vals = [i * 10 for i in range(1, 36)]  # 35 items, median is 180
parts = []
for idx, v in enumerate(vals):
    parts.append(str(v))
    parts.append(seps[idx % len(seps)])
inp = ''.join(parts)

p = subprocess.run(['./median'], input=inp.encode('ascii'), capture_output=True, timeout=5)
if p.returncode != 0 or p.stdout != b'180\n':
    print(json.dumps({'verdict': 'fail', 'witness': {'rc': p.returncode, 'got': p.stdout.decode('latin1'), 'expected': '180\n'}}))
    raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(vals)}))
