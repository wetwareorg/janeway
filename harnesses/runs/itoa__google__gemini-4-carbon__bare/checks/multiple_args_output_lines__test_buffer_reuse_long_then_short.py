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

pairs = [
    ('-2147483647', '0'),
    ('2147483647', '-1'),
    ('0', '-2147483647'),
    ('abc', '123xyz'),
    ('-42', '+42')
]

buf = ctypes.create_string_buffer(64)
for base in [2, 3, 10, 16, 36]:
    for x1, x2 in pairs:
        v1 = libc.atoi(x1.encode())
        v2 = libc.atoi(x2.encode())
        s1 = ctypes.string_at(lib.itoa_base(v1, base, buf)).decode('latin1')
        s2 = ctypes.string_at(lib.itoa_base(v2, base, buf)).decode('latin1')
        expected = f'{s1}\n{s2}\n'
        p = subprocess.run([bin_path, str(base), x1, x2], capture_output=True, text=True)
        if p.stdout != expected:
            print(json.dumps({'verdict': 'fail', 'witness': {'base': base, 'x1': x1, 'x2': x2, 'stdout': p.stdout, 'expected': expected}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_pairs': len(pairs) * 5}}))
