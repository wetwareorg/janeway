import ctypes, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
digits = "0123456789abcdefghijklmnopqrstuvwxyz"
rng = random.Random(0)
pairs = [(n, b) for n in [1, 2, 10, 35, 36, 2147483646, 2147483647] for b in range(2, 37)]
for _ in range(500):
    pairs.append((rng.randint(1, 2**31 - 1), rng.randint(2, 36)))
for n, b in pairs:
    buf = ctypes.create_string_buffer(b"Z" * 40, 40)
    s = lib.itoa_base(n, b, buf).decode("ascii", errors="replace")
    allowed = set(digits[:b])
    if not s or any(ch not in allowed for ch in s) or int(s, b) != n:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": b, "got": s}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
