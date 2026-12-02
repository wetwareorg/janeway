import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [(0, 0), (1, 2), (-3, -2), (-1, 0), (2**31 - 1, -(2**31 - 1)), (-2**31, 2**31 - 1), (1500000000, -1500000001), (1073741823, 1073741824), (-1073741824, -1073741824)]
while len(pairs) < 250:
    a = rng.randint(-2**31, 2**31 - 1)
    b = rng.randint(-2**31, 2**31 - 1)
    if -2**31 <= a + b <= 2**31 - 1:
        pairs.append((a, b))
for a, b in pairs:
    exp = f"{int((a + b) / 2)}\n"
    p = subprocess.run(["./prog"], input=f"{a} {b}".encode(), capture_output=True)
    if p.returncode != 0 or p.stdout.decode() != exp:
        print(json.dumps({"verdict": "fail", "witness": {"a": a, "b": b, "out": p.stdout.decode(), "exp": exp, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
