import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

prefixes = [b'0', b'42', b'10 20 30', b'-5 ', b'0 ']
suffixes = [b'x10', b'.99', b'e3', b'abc', b' x10', b' +abc', b' -abc', b'\x00 999', b',100']

for x0 in prefixes:
    p0 = subprocess.run(['./median'], input=x0, capture_output=True)
    assert p0.returncode == 0
    for x1 in suffixes:
        px1 = subprocess.run(['./median'], input=x1, capture_output=True)
        if px1.returncode != 1:
            continue
        p_cat = subprocess.run(['./median'], input=x0 + x1, capture_output=True)
        if p_cat.returncode != 0 or p_cat.stdout != p0.stdout:
            print(json.dumps({
                'verdict': 'fail',
                'witness': {
                    'x0': x0.decode('latin1'),
                    'x1': x1.decode('latin1'),
                    'stdout_x0': p0.stdout.decode('latin1'),
                    'stdout_concat': p_cat.stdout.decode('latin1'),
                    'exit_concat': p_cat.returncode
                }
            }))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'tested prefix+suffix concatenations including 0 + x10 and floats'}))
