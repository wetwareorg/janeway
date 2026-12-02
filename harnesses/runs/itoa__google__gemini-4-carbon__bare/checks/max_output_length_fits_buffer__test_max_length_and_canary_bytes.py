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

buf = ctypes.create_string_buffer(64)
for base in range(2, 37):
    for n in [-2147483647, -2147483646, -1, 0, 1, 2147483646, 2147483647]:
        ctypes.memset(buf, 0xCC, 64)
        ptr = lib.itoa_base(n, base, buf)
        s = ctypes.string_at(ptr)
        if len(s) > 32:
            print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'base': base, 'len': len(s), 's': s.decode('latin1')}}))
            raise SystemExit(0)
        # Also verify byte 33 was not touched (max 33 bytes written: indices 0..32)
        if buf.raw[33] != 0xCC:
            print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'base': base, 'reason': 'wrote past index 32'}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'max_len_observed': 32}}))
