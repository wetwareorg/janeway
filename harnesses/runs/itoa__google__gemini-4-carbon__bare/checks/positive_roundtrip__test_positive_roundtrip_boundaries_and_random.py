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

INT_MAX = 2147483647
rng = random.Random(42)
allowed = set('0123456789abcdefghijklmnopqrstuvwxyz')

nums = [1, 2, 35, 36, 37, INT_MAX - 1, INT_MAX]
for k in range(1, 31):
    nums.extend([(1 << k) - 1, 1 << k, (1 << k) + 1])
for _ in range(2000):
    nums.append(rng.randint(1, INT_MAX))

buf = ctypes.create_string_buffer(64)
for base in range(2, 37):
    p = 1
    extra = []
    while p <= INT_MAX // base:
        p *= base
        extra.extend([p - 1, p, min(INT_MAX, p + 1)])
    for n in nums + extra:
        if n <= 0 or n > INT_MAX:
            continue
        ctypes.memset(buf, 0xAA, 64)
        ptr = lib.itoa_base(n, base, buf)
        s = ctypes.string_at(ptr).decode('latin1')
        if not s or s[0] == '0' or any(ch not in allowed for ch in s) or int(s, base) != n:
            print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'base': base, 's': s}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'bases': '2..36', 'sample_count': len(nums)}}))
