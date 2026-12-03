import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    ("42abc", 42),
    ("10.99 100", 10),
    ("0x10", 0),
    ("5+100", 5),
    ("-7-80", -7),
    ("12e5", 12),
    ("3000000000abc", 3000000000),
]
for _ in range(200):
    v = rng.randint(-2**31, 2**31 - 1)
    suf = rng.choice(["a", ".5", "+99", "-99", "x10", "_20", "!100"]) + " 999"
    cases.append((f"{v}{suf}", v))
for inp, v in cases:
    p = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    got = p.stdout.decode("utf-8", errors="replace")
    exp = f"{v}\n"
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": exp, "got": got, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
