import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

cases = [
    b'',
    b'   \t\n\r\x0b\x0c  ',
    b'abc',
    b'+',
    b'-',
    b'+ abc',
    b'- 5',
    b'.5',
    b'\x00123',
    '\u0661\u0662'.encode('utf-8'),
    b'--1',
    b'++1',
]

for inp in cases:
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    if res.returncode != 1 or res.stderr != b'median: no input\n' or res.stdout != b'':
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'input_hex': inp.hex(),
                'returncode': res.returncode,
                'stdout': res.stdout.decode('latin1'),
                'stderr': res.stderr.decode('latin1')
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_cases': len(cases)}}))
