import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    ("0", "0\n"), ("1", "1\n"), ("-1", "-1\n"),
    (str(-2**31), f"{-2**31}\n"), (str(2**31 - 1), f"{2**31 - 1}\n"),
    ("007", "007\n"), ("-0", "-0\n"), ("+7", "+7\n")
]
for _ in range(200):
    v = rng.randint(-100000, 100000)
    cases.append((f"  {v}  ", f"{v}\n"))
for inp, expected in cases:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    out = r.stdout.decode("latin1")
    if r.returncode != 0 or out != expected:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": expected, "got": out, "rc": r.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
