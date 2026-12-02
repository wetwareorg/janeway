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

candidates = ['abc', '', '   ', '+', '-', '+-1', '-+1', '0x10', '0XFF', '0b101', '-0', '+0', '  -0xyz', 'NaN', 'inf', '\t\n0', '١٢٣']
zero_inputs = [s for s in candidates if libc.atoi(s.encode('utf-8')) == 0]

for base in [2, 8, 10, 16, 36]:
    for s in zero_inputs:
        p = subprocess.run([bin_path, str(base), s], capture_output=True, text=True)
        if p.stdout != '0\n':
            print(json.dumps({'verdict': 'fail', 'witness': {'base': base, 'arg': s, 'stdout': p.stdout, 'rc': p.returncode}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'zero_inputs_tested': zero_inputs}}))
