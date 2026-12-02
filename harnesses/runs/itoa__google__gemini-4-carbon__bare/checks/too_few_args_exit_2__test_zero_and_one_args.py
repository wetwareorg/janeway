import os, subprocess, json, ctypes

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

bin_path = './itoa_bin'
subprocess.run(['gcc', '-O2', '-o', bin_path, c_file], check=True)

test_cases = [
    [],
    ['10'],
    [''],
    ['0'],
    ['999'],
    ['-5'],
    ['a' * 10000]
]

for args in test_cases:
    p = subprocess.run([bin_path] + args, capture_output=True, text=True)
    if p.returncode != 2 or p.stderr != 'usage: itoa BASE N...\n' or p.stdout != '':
        print(json.dumps({'verdict': 'fail', 'witness': {'args': args, 'rc': p.returncode, 'out': p.stdout, 'err': p.stderr}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_arg_lists': len(test_cases)}}))
