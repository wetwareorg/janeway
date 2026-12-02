import ctypes, json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
for base in range(2, 37):
    buf = ctypes.create_string_buffer(b"X" * 64, 64)
    out = lib.itoa_base(0, base, buf)
    if out != b"0" or buf.value != b"0":
        print(json.dumps({"verdict": "fail", "witness": {"base": base, "out": out.decode("latin1")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 35}))
