import ctypes, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", "libitoa.so", os.path.join(SRC, "itoa.c")], check=True)
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
lib = ctypes.CDLL("./libitoa.so")
lib.itoa_base.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p]
lib.itoa_base.restype = ctypes.c_char_p
libc = ctypes.CDLL(None)
libc.atoi.argtypes = [ctypes.c_char_p]
libc.atoi.restype = ctypes.c_int
rng = random.Random(0)
triples = [("2", "-2147483647", "0"), ("36", "2147483647", "-1"), (" 16xyz", "+255!", "foo"), ("10", "", "é")]
for _ in range(200):
    b = str(rng.randint(2, 36)) + rng.choice(["", "x", " "])
    x1 = str(rng.randint(-2**31 + 1, 2**31 - 1))
    x2 = rng.choice([str(rng.randint(-2**31 + 1, 2**31 - 1)), "abc", "0", "-0"])
    triples.append((b, x1, x2))
for x0, x1, x2 in triples:
    b = libc.atoi(x0.encode("utf-8"))
    b1, b2 = ctypes.create_string_buffer(40), ctypes.create_string_buffer(40)
    s1 = lib.itoa_base(libc.atoi(x1.encode("utf-8")), b, b1).decode("latin1")
    s2 = lib.itoa_base(libc.atoi(x2.encode("utf-8")), b, b2).decode("latin1")
    res = subprocess.run(["./prog", x0, x1, x2], capture_output=True, text=True)
    exp = f"{s1}\n{s2}\n"
    if res.returncode != 0 or res.stderr != "" or res.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": {"args": [x0, x1, x2], "got": res.stdout, "exp": exp, "rc": res.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(triples)}))
