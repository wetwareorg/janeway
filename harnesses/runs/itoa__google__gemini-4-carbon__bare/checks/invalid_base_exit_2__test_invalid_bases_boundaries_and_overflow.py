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

bases = ['1', '0', '-1', '-2', '-36', '37', '38', '100', 'abc', '', '   ', '+1', '-0', '2147483647', '-2147483648', '999999999999999999999', '-999999999999999999999']
checked = []
for b in bases:
    val = libc.atoi(b.encode('utf-8'))
    if val < 2 or val > 36:
        checked.append(b)
        p = subprocess.run([bin_path, b, '123'], capture_output=True, text=True)
        if p.returncode != 2 or p.stderr != 'itoa: base must be 2..36\n' or p.stdout != '':
            print(json.dumps({'verdict': 'fail', 'witness': {'base': b, 'c_atoi': val, 'rc': p.returncode, 'out': p.stdout, 'err': p.stderr}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'checked_bases': checked[:10]}}))
