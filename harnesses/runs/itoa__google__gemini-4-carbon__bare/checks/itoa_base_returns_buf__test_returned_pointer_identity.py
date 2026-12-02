import os, subprocess, json, ctypes

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

so_path = './libitoa.so'
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-Dmain=itoa_main', '-o', so_path, c_file], check=True)
lib = ctypes.CDLL(so_path)
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_void_p]
lib.itoa_base.restype = ctypes.c_void_p

raw = ctypes.create_string_buffer(128)
base_addr = ctypes.addressof(raw)

for offset in range(8):
    buf_ptr = base_addr + offset
    for base in [2, 10, 16, 36]:
        for n in [-2147483647, -1, 0, 1, 2147483647]:
            ret = lib.itoa_base(n, base, buf_ptr)
            if ret != buf_ptr:
                print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'base': base, 'buf_ptr': buf_ptr, 'ret': ret}}))
                raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'checked_alignments': 8}}))
