import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [(-2**31, 2**31 - 1), (0, 10), (-10, 0), (1, 3), (-5, 5)]
while len(pairs) < 250:
    a = rng.randint(-2**31, 2**31 - 1)
    b = rng.randint(-2**31, 2**31 - 1)
    if -2**31 <= a + b <= 2**31 - 1:
        pairs.append((a, b))
for a, b in pairs:
    p_nl = subprocess.run(["./prog"], input=f"{a}\n{b}".encode(), capture_output=True)
    p_sp = subprocess.run(["./prog"], input=f"{a} {b}".encode(), capture_output=True)
    if p_nl.returncode != 0 or p_sp.returncode != 0 or p_nl.stdout != p_sp.stdout or p_nl.stdout == b"":
        print(json.dumps({"verdict": "fail", "witness": {"a": a, "b": b, "nl": p_nl.stdout.decode(), "sp": p_sp.stdout.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
