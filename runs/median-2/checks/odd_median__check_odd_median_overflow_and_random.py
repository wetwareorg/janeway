import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
lists = [
    [0],
    [2**31 - 1, -2**31, 0],
    [1500000000, -1500000000, -1500000000],
    [1500000000, 1500000000, -1500000000],
    [-2000000000, 1000000000, 1200000000, -1900000000, 0],
    [3, 1, 2]
]
for _ in range(200):
    k = 2 * rng.randint(0, 25) + 1
    lists.append([rng.randint(-100000, 100000) for _ in range(k)])
for lst in lists:
    inp = " ".join(str(x) for x in lst)
    expected = f"{sorted(lst)[len(lst)//2]}\n"
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    got = r.stdout.decode("latin1")
    if r.returncode != 0 or got != expected:
        print(json.dumps({"verdict": "fail", "witness": {"list": lst, "expected": expected, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(lists)}))
