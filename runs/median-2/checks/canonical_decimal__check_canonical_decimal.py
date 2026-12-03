import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [("007", "7\n"), ("+5", "5\n"), ("-0", "0\n"), ("+0", "0\n"), ("008", "8\n"), ("009", "9\n"), ("+2147483647", "2147483647\n"), ("-0002147483648", "-2147483648\n")]
for _ in range(200):
    v = rng.randint(-2**31, 2**31 - 1)
    z = "0" * rng.randint(0, 6)
    if v > 0:
        s = rng.choice(["", "+"]) + z + str(v)
    elif v == 0:
        s = rng.choice(["", "+", "-"]) + z + "0"
    else:
        s = "-" + z + str(-v)
    cases.append((s, f"{v}\n"))
for inp, exp in cases:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True, timeout=2)
    if r.returncode != 0 or r.stdout.decode("utf-8", "replace") != exp or r.stderr != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": exp, "rc": r.returncode, "out": r.stdout.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
