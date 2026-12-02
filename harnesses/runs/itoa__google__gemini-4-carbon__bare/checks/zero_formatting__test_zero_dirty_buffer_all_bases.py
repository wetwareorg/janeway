import os, subprocess, json, ctypes

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

so_path = './libitoa.so'
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-Dmain=itoa_main', '-o', so_path, c_file], check=True)
lib = ctypes.CDLL(so_path)
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_void_p

for base in range(2, 37):
    buf = ctypes.create_string_buffer(b'\xff' * 64, 64)
    res_ptr = lib.itoa_base(0, base, buf)
    out = ctypes.string_at(res_ptr).decode('latin1')
    if out != '0':
        print(json.dumps({'verdict': 'fail', 'witness': {'base': base, 'out': out}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'bases_checked': '2..36'}}))
