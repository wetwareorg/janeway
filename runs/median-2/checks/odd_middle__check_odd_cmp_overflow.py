import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    [2000000000, -2000000000, 0],
    [-2000000000, 2000000000, 0],
    [0, 2000000000, -2000000000],
    [2147483647, -2147483648, 0],
    [-2147483648, 2147483647, 5],
    [2000000000, 1900000000, -2000000000, -1900000000, 0],
    [0],
    [1, 3, 2],
]
for _ in range(200):
    k = 2 * rng.randint(0, 20) + 1
    cases.append([rng.randint(-2**31, 2**31 - 1) for _ in range(k)])
for arr in cases:
    inp = " ".join(map(str, arr))
    p = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    exp = f"{sorted(arr)[len(arr)//2]}\n"
    got = p.stdout.decode("utf-8", errors="replace")
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": arr, "expected": exp, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
