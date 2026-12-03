import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [(-1000000, 1000000), (-1, 0), (1, 2), (0, 100), (-50, 50)] + [
    (rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)) for _ in range(200)
]
for a, b in pairs:
    p1 = subprocess.run(["./prog"], input=f"{a}\n{b}".encode(), capture_output=True)
    p2 = subprocess.run(["./prog"], input=f"{a} {b}".encode(), capture_output=True)
    if p1.returncode != 0 or p2.returncode != 0 or p1.stdout != p2.stdout or p1.stdout == b"":
        print(json.dumps({"verdict": "fail", "witness": {"pair": [a, b], "nl": p1.stdout.decode(), "sp": p2.stdout.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
