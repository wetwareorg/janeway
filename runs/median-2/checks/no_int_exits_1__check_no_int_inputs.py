import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["", " ", "\t\r\n", "abc", "+", "-", "+abc", "-xyz", ".5", "+-1", "--1", "++1", "\u0661\u0662", "\u00b2", "nan", "inf", ",123"]
alpha = "abcdefghijklmnopqrstuvwxyz!@#$%^&*()_=[]{};':,.<>/?~`\t\n "
for _ in range(200):
    s = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 25)))
    if rng.random() < 0.3:
        s = rng.choice(["+", "-"]) + ("a" + s)
    cases.append(s)
for c in cases:
    p = subprocess.run(["./prog"], input=c.encode("utf-8"), capture_output=True)
    if p.returncode != 1 or p.stderr != b"median: no input\n" or p.stdout != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": c, "rc": p.returncode, "out": p.stdout.decode("utf-8", "replace"), "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
