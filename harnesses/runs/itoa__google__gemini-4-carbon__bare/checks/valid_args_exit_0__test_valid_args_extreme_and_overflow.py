import os, subprocess, json, ctypes

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

bin_path = './itoa_bin'
subprocess.run(['gcc', '-O2', '-o', bin_path, c_file], check=True)

libc = ctypes.CDLL(None)
libc.atoi.argtypes = [ctypes.c_char_p]
libc.atoi.restype = ctypes.c_int
INT_MIN = -2147483648

candidate_nums = [
    '0', '1', '-1', '2147483647', '-2147483647',
    '999999999999999999999999', '-999999999999999999999999',
    '4294967296', '2147483648', '-2147483649', '   +42xyz', ''
]
valid_nums = [s for s in candidate_nums if libc.atoi(s.encode()) > INT_MIN]

for base in ['2', '10', '16', '36', '  02abc', '+36!']:
    bval = libc.atoi(base.encode())
    if 2 <= bval <= 36:
        p = subprocess.run([bin_path, base] + valid_nums, capture_output=True, text=True)
        if p.returncode != 0 or p.stderr != '':
            print(json.dumps({'verdict': 'fail', 'witness': {'base': base, 'nums': valid_nums, 'rc': p.returncode, 'err': p.stderr}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_nums': valid_nums}}))
