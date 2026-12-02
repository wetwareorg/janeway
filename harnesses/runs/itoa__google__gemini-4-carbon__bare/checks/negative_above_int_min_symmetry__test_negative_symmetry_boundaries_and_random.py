import os, subprocess, json, ctypes, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise RuntimeError('itoa.c not found')

so_path = './libitoa.so'
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-Dmain=itoa_main', '-o', so_path, c_file], check=True)
lib = ctypes.CDLL(so_path)
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_void_p

INT_MIN = -2147483648
rng = random.Random(12345)
nums = [-1, -2, -35, -36, -37, INT_MIN + 2, INT_MIN + 1]
for _ in range(2000):
    nums.append(rng.randint(INT_MIN + 1, -1))

buf1 = ctypes.create_string_buffer(64)
buf2 = ctypes.create_string_buffer(64)

for base in range(2, 37):
    for n in nums:
        ctypes.memset(buf1, 0x55, 64)
        ctypes.memset(buf2, 0x55, 64)
        s_neg = ctypes.string_at(lib.itoa_base(n, base, buf1)).decode('latin1')
        s_pos = ctypes.string_at(lib.itoa_base(-n, base, buf2)).decode('latin1')
        if s_neg != '-' + s_pos:
            print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'base': base, 's_neg': s_neg, 's_pos': s_pos}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_negatives': len(nums)}}))
