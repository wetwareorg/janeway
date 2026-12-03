import json, os, random, re, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["", " ", "xyz", "+", "-", "0", "1", "-1", str(-2**31), str(2**31-1), " ".join(map(str, range(50)))]
for _ in range(200):
    if rng.random() < 0.3:
        cases.append("".join(rng.choice(" abc\n\t") for _ in range(10)))
    else:
        nums = [str(rng.randint(-2**31, 2**31-1)) for _ in range(rng.randint(1, 40))]
        cases.append(" ".join(nums))
for c in cases:
    has_int = re.match(r"^\s*[+-]?\d", c, re.ASCII) is not None
    p = subprocess.run(["./prog"], input=c.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ok = (p.returncode == 0 and p.stderr == b"") if has_int else (p.returncode != 0)
    if not ok:
        print(json.dumps({"verdict": "fail", "witness": {"input": c[:60], "rc": p.returncode, "err": p.stderr.decode("latin1")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
