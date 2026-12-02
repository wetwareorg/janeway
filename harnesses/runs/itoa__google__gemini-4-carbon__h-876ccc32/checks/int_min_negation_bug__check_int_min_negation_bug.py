import ctypes, json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
digits = "0123456789abcdefghijklmnopqrstuvwxyz"
def u64_base(v, b):
    out = []
    while v > 0:
        out.append(digits[v % b])
        v //= b
    return "".join(reversed(out))
for b in range(2, 37):
    buf = ctypes.create_string_buffer(b"X" * 64, 64)
    raw_ptr = lib.itoa_base(-2147483648, b, buf)
    s = raw_ptr.decode("latin1")
    true_repr = "-" + u64_base(2147483648, b)
    cli = subprocess.run(["./prog", str(b), "-2147483648"], capture_output=True)
    if cli.returncode < 0 or len(s) > 2 or s == true_repr:
        print(json.dumps({"verdict": "fail", "witness": {"base": b, "len": len(s), "got": repr(s), "cli_rc": cli.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 35}))
