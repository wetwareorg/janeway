import ctypes, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
rng = random.Random(0)
pairs = [(n, b) for n in [-1, -2, -35, -36, -2147483646, -2147483647] for b in range(2, 37)]
for _ in range(500):
    pairs.append((rng.randint(-2**31 + 1, -1), rng.randint(2, 36)))
for n, b in pairs:
    raw = ctypes.create_string_buffer(b"!" * 40, 40)
    neg_str = lib.itoa_base(n, b, raw).decode("latin1")
    guard = raw.raw[34:40]
    pos_buf = ctypes.create_string_buffer(b"?" * 40, 40)
    pos_str = lib.itoa_base(-n, b, pos_buf).decode("latin1")
    if neg_str != "-" + pos_str or guard != b"!!!!!!":
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": b, "got": neg_str, "exp": "-" + pos_str}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
