import json, os, random, re, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    "0\n", "-0\n", "2147483647\n", "-2147483648\n",
    "-2147483648 2147483647\n", "1 2 foo bar\n", "1.5 2.5\n"
]
for _ in range(200):
    k = rng.randint(1, 60)
    cases.append(" ".join(str(rng.randint(-2**31, 2**31 - 1)) for _ in range(k)) + rng.choice(["\n", " junk\n", ""]))
pat = re.compile(r"^-?[0-9]+\n\Z")
for s in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    out = p.stdout.decode("utf-8", "replace")
    if pat.match(out) is None:
        print(json.dumps({"verdict": "fail", "witness": {"input": s[:80], "out": out}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
