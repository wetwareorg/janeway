import ctypes, json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
cases = [(255, 16, "ff"), (-10, 2, "-1010"), (35, 36, "z"), (2147483647, 2, "1" * 31)]
for n, b, exp in cases:
    buf = ctypes.create_string_buffer(40)
    got = lib.itoa_base(n, b, buf).decode("latin1")
    cli = subprocess.run(["./prog", str(b), str(n)], capture_output=True, text=True)
    if got != exp or cli.returncode != 0 or cli.stdout != exp + "\n":
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": b, "got": got, "cli": cli.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
