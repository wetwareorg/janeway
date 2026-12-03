import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    "0", "1", "-1", "+1", str(-2**31), str(2**31 - 1),
    f"{2**31 - 1} {-2**31}", "9" * 50, "-" + "9" * 50,
    "00000", "   +0042xyz",
    " ".join(str(i) for i in range(17)),
    " ".join(str(i) for i in range(100))
]
for _ in range(200):
    k = rng.randint(1, 40)
    nums = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(k)]
    tail = rng.choice(["", " abc", "\n", " .5"])
    cases.append(" ".join(nums) + tail)
for c in cases:
    p = subprocess.run(["./prog"], input=c.encode("utf-8"), capture_output=True)
    if p.returncode != 0 or p.stderr != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": c[:80], "rc": p.returncode, "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
