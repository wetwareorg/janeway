import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)

def oracle_median(nums):
    s = sorted(nums)
    k = len(s)
    if k % 2 == 1:
        return s[k // 2]
    total = s[k // 2 - 1] + s[k // 2]
    return int(total / 2)

good = [("5 foo", "5\n"), ("5foo", "5\n"), ("-2147483648 xyz 100", "-2147483648\n"), ("2147483647 \u2603", "2147483647\n")]
bad = ["bar 5", "foo", "", "   \n\t  ", "\u2603 5", "+foo 5", "-bar 5"]
for _ in range(200):
    nums = [rng.randint(-10**8, 10**8) for _ in range(rng.randint(1, 25))]
    junk = rng.choice(["foo", "bar", "xyz", "\u00e9", "abc 123"])
    good.append((" ".join(map(str, nums)) + " " + junk, f"{oracle_median(nums)}\n"))
    bad.append(junk + " " + " ".join(map(str, nums)))
for inp, exp in good:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True, timeout=2)
    if r.returncode != 0 or r.stdout.decode("utf-8", "replace") != exp or r.stderr != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": r.returncode, "out": r.stdout.decode("utf-8", "replace")}}))
        raise SystemExit(0)
for inp in bad:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True, timeout=2)
    if r.returncode != 1 or r.stdout != b"" or r.stderr != b"median: no input\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": r.returncode, "out": r.stdout.decode("utf-8", "replace"), "err": r.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(good) + len(bad)}))
