import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
lists = [
    [0],
    [2147483647, -2147483648, 0],
    [2000000000, -2000000000, 0],
    [-2000000000, 2000000000, 1000000000],
    [1500000000, -1500000000, -1500000000, 0, 1500000000],
    [3, 1, 2],
]
for _ in range(200):
    k = 2 * rng.randint(0, 25) + 1
    lists.append([rng.randint(-10**9, 10**9) for _ in range(k)])
for xs in lists:
    s = " ".join(map(str, xs)) + "\n"
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    want = f"{sorted(xs)[len(xs) // 2]}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != want:
        print(json.dumps({"verdict": "fail", "witness": {"xs": xs, "expected": want, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(lists)}))
