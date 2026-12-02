import ctypes, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
libc = ctypes.CDLL(None)
libc.atoi.argtypes = [ctypes.c_char_p]
libc.atoi.restype = ctypes.c_int
rng = random.Random(0)
bases = ["", "0", "1", "-1", "37", "38", "-2147483648", "2147483647", "abc", "λ"]
while len(bases) < 210:
    b = str(rng.choice([rng.randint(-100000, 1), rng.randint(37, 100000)]))
    bases.append(b)
tried = 0
for b in bases:
    val = libc.atoi(b.encode("utf-8"))
    if 2 <= val <= 36:
        continue
    args = [b, str(rng.randint(-1000, 1000))] + ([str(rng.randint(0, 99))] if rng.random() < 0.5 else [])
    res = subprocess.run(["./prog"] + args, capture_output=True, text=True)
    tried += 1
    if res.returncode != 2 or res.stdout != "" or res.stderr != "itoa: base must be 2..36\n":
        print(json.dumps({"verdict": "fail", "witness": {"args": args, "rc": res.returncode, "out": res.stdout, "err": res.stderr}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
