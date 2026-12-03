import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
def tdiv2(n):
    return -((-n) // 2) if n < 0 else n // 2
rng = random.Random(0)
lists = [
    [-4, -1],
    [-1, 0],
    [-3, -2],
    [1, 2, 3, 4],
    [1500000000, 1500000000],
    [-1500000000, -1500000000],
    [2000000000, -2000000000, 0, 10],
]
for _ in range(200):
    k = 2 * rng.randint(1, 25)
    lists.append([rng.randint(-10**9, 10**9) for _ in range(k)])
for xs in lists:
    s = " ".join(map(str, xs)) + "\n"
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    ys = sorted(xs)
    m = len(ys) // 2
    want = f"{tdiv2(ys[m - 1] + ys[m])}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != want:
        print(json.dumps({"verdict": "fail", "witness": {"xs": xs, "expected": want, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(lists)}))
