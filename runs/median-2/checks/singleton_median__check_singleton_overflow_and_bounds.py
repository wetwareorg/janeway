import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    ("0\n", 0), ("-0\n", 0), ("+007\n", 7), ("-2147483648\n", -2147483648),
    ("2147483647\n", 2147483647), ("42abc\n", 42), ("  -19.88  ", -19),
    ("2147483648\n", 2147483648), ("-2147483649\n", -2147483649),
    ("99999999999999999999\n", 99999999999999999999)
]
for _ in range(200):
    v = rng.randint(-2**31, 2**31 - 1)
    cases.append((f"  {v}  xyz\n", v))
for s, expected in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    want = f"{expected}\n".encode("utf-8")
    if p.returncode != 0 or p.stdout != want:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "expected": f"{expected}\n", "got": p.stdout.decode("utf-8", "replace"), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
