import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["0", "1", "-1", "2147483647", "-2147483648", "999999999999999999999", "-999999999999999999999", "+42", "0007", "1xyz", "-2147483648 2147483647", "2147483647 2147483647", "1 \u2603"]
for _ in range(200):
    k = rng.randint(1, 40)
    nums = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(k)]
    tail = rng.choice(["", " abc", ".5", ",9", " --"])
    cases.append(" ".join(nums) + tail)
for s in cases:
    res = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    err, rc = res.stderr.decode("utf-8", "replace"), res.returncode
    if rc != 0 or err != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "stderr": err, "rc": rc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
