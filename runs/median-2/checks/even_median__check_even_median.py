import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
lists = [
    [0, 1], [-1, 0], [-3, 0], [-3, -2], [1, 2, 3, 4], [10, -10],
    list(range(16)), list(range(18)), list(range(32)), list(range(34))
]
for _ in range(200):
    k = 2 * rng.randint(1, 25)
    lists.append([rng.randint(-100000, 100000) for _ in range(k)])
for lst in lists:
    inp = " ".join(str(x) for x in lst)
    s = sorted(lst)
    total = s[len(s)//2 - 1] + s[len(s)//2]
    q = int(total / 2)
    expected = f"{q}\n"
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    got = r.stdout.decode("latin1")
    if r.returncode != 0 or got != expected:
        print(json.dumps({"verdict": "fail", "witness": {"list": lst, "expected": expected, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(lists)}))
