import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    "0\n", "1\n", "-1\n", "2147483647\n", "-2147483648\n",
    "2147483647 -2147483648\n", "-2147483648 2147483647 0 -1 1\n",
    "42 trailing_junk!\n", "+0 -000 1.9\n",
    " ".join(str(i) for i in range(100)) + "\n",
    " ".join(str(rng.choice([-2147483648, 2147483647, 0, -1, 1])) for _ in range(200)) + "\n"
]
for _ in range(200):
    k = rng.randint(1, 70)
    nums = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(k)]
    tail = rng.choice(["", "\n", " xyz\n", ".99 abc"])
    cases.append(" ".join(nums) + tail)
for s in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    if p.returncode != 0 or p.stderr != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": s[:120], "rc": p.returncode, "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
