import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

nonempty_cases = [
    b'0',
    b'0x10',
    b'-2147483648 2147483647',
    b'2147483647 2147483647',
    b'-2147483648 -2147483648',
    b'999999999999999999999999999999',
    (' '.join(str(i) for i in range(100))).encode(),
]
empty_cases = [b'', b'   ', b'xyz', b'-a']

for inp in nonempty_cases:
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    if res.returncode != 0:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': inp.decode('latin1'), 'rc': res.returncode}}))
        raise SystemExit(0)

for inp in empty_cases:
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    if res.returncode == 0:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': inp.decode('latin1'), 'rc': res.returncode}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'nonempty': len(nonempty_cases), 'empty': len(empty_cases)}}))
