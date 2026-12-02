import os, subprocess, json, ctypes

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

bin_path = './itoa_bin'
subprocess.run(['gcc', '-O2', '-o', bin_path, c_file], check=True)

so_path = './libitoa.so'
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-Dmain=itoa_main', '-o', so_path, c_file], check=True)
lib = ctypes.CDLL(so_path)
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_void_p

libc = ctypes.CDLL(None)
libc.atoi.argtypes = [ctypes.c_char_p]
libc.atoi.restype = ctypes.c_int

INT_MIN = -2147483648
INT_MAX = 2147483647

base_strs = ['16xyz', '  +10abc', '002!', '36.99', '0x10', '4294967312']
num_strs = ['255xyz', '  -42.5', '+007bond', '0x10', '-0abc', '2147483647!', '-2147483647?', '999999999999999999999', '4294967297']

buf = ctypes.create_string_buffer(64)
tested = 0
for b_s in base_strs:
    b_val = libc.atoi(b_s.encode('utf-8'))
    if 2 <= b_val <= 36:
        for n_s in num_strs:
            n_val = libc.atoi(n_s.encode('utf-8'))
            if INT_MIN < n_val <= INT_MAX:
                tested += 1
                expected = ctypes.string_at(lib.itoa_base(n_val, b_val, buf)).decode('latin1') + '\n'
                p = subprocess.run([bin_path, b_s, n_s], capture_output=True, text=True)
                if p.stdout != expected:
                    print(json.dumps({'verdict': 'fail', 'witness': {'base_arg': b_s, 'num_arg': n_s, 'stdout': p.stdout, 'expected': expected}}))
                    raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'pairs_tested': tested}}))
