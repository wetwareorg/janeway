import ctypes, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
digits = "0123456789abcdefghijklmnopqrstuvwxyz"
rng = random.Random(0)
pairs = []
for b in range(2, 37):
    for n in {1, max(1, b - 1), b, b + 1, 2147483647}:
        pairs.append((n, b))
for _ in range(500):
    pairs.append((rng.randint(1, 2**31 - 1), rng.randint(2, 36)))
for n, b in pairs:
    buf1 = ctypes.create_string_buffer(40)
    got = lib.itoa_base(n, b, buf1).decode("latin1")
    if n < b:
        exp = digits[n]
    else:
        buf2 = ctypes.create_string_buffer(40)
        exp = lib.itoa_base(n // b, b, buf2).decode("latin1") + digits[n % b]
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": b, "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
