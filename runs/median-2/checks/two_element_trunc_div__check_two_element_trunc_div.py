import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
def in_i32(v):
    return -2**31 <= v <= 2**31 - 1
pairs = [(0, 0), (1, 2), (-1, -2), (-4, -1), (-3, 0), (-1, 2), (2, -1), (-2**31, 0), (0, -2**31), (-2**31 + 1, 0), (0, 2**31 - 1), (-1073741824, 1073741823), (1073741823, -1073741824)]
while len(pairs) < 260:
    a = rng.randint(-2**30, 2**30 - 1)
    b = rng.randint(-2**30, 2**30 - 1)
    pairs.append((a, b))
for a, b in pairs:
    if not (in_i32(a) and in_i32(b) and in_i32(a - b) and in_i32(b - a) and in_i32(a + b)):
        continue
    s = f"{a} {b}"
    res = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    out = res.stdout.decode("utf-8", "replace")
    exp = f"{int((a + b) / 2)}\n"
    if out != exp or res.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": a, "x1": b, "stdout": out, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
