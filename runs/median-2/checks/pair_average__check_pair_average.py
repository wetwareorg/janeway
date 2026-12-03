import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
def tdiv2(n):
    return -((-n) // 2) if n < 0 else n // 2
rng = random.Random(0)
pairs = [
    (0, 0), (-1, 0), (0, -1), (-4, -1), (-1, -4), (1, -2),
    (-2147483648, 2147483647), (2147483647, -2147483648),
    (2000000000, -2000000000), (-2000000000, 2000000000),
    (1073741823, 1073741824), (-1073741824, -1073741824)
]
while len(pairs) < 220:
    a = rng.randint(-2**31, 2**31 - 1)
    b = rng.randint(-2**31, 2**31 - 1)
    if -2**31 <= a + b <= 2**31 - 1:
        pairs.append((a, b))
for a, b in pairs:
    s = f"{a} {b}\n"
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    want = f"{tdiv2(a + b)}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != want:
        print(json.dumps({"verdict": "fail", "witness": {"pair": [a, b], "expected": want, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
