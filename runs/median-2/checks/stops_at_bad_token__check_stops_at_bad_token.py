import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [(0, 0), (-100, -100), (1, 2), (-2**31, 2**31 - 1), (1000, 2000)]
while len(pairs) < 250:
    a = rng.randint(-2**31, 2**31 - 1)
    b = rng.randint(-2**31, 2**31 - 1)
    if -2**31 <= a + b <= 2**31 - 1:
        pairs.append((a, b))
for a, b in pairs:
    p1 = subprocess.run(["./prog"], input=f"{a} {b} x 99".encode(), capture_output=True, timeout=2)
    p2 = subprocess.run(["./prog"], input=f"{a} {b}".encode(), capture_output=True, timeout=2)
    if p1.returncode != 0 or p2.returncode != 0 or p1.stdout != p2.stdout or p1.stdout == b"":
        print(json.dumps({"verdict": "fail", "witness": {"a": a, "b": b, "out1": p1.stdout.decode(), "out2": p2.stdout.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
