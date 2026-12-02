import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

test_inputs = [
    b'',
    b'   \t\n\r\f\v  ',
    b'abc',
    b'+abc',
    b'-abc',
    b'+',
    b'-',
    b'.5',
    b'\x00123',
    b'\xc2\xa0123',
    b'NaN',
    b'inf',
    b'--1',
    b'++1'
]

for inp in test_inputs:
    p = subprocess.run(['./median'], input=inp, capture_output=True)
    if p.returncode != 1 or p.stderr != b'median: no input\n' or p.stdout != b'':
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'input_repr': repr(inp),
                'returncode': p.returncode,
                'stdout': repr(p.stdout),
                'stderr': repr(p.stderr)
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': f'tested {len(test_inputs)} non-integer inputs'}))
