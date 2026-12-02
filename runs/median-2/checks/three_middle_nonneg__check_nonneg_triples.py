import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
MAX = 2**31 - 1
cases = [
    (0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 2, 3),
    (0, 0, MAX), (0, MAX, MAX), (MAX, MAX, MAX),
    (0, 1, MAX), (1, MAX - 1, MAX), (MAX - 2, MAX - 1, MAX)
]
rng = random.Random(0)
for _ in range(250):
    t = sorted(rng.randint(0, MAX) for _ in range(3))
    cases.append((t[0], t[1], t[2]))
for a, b, c in cases:
    res = subprocess.run(["./prog"], input=f"{a} {b} {c}\n", text=True, capture_output=True)
    if res.returncode != 0 or res.stdout != f"{b}\n":
        print(json.dumps({"verdict": "fail", "witness": {"triple": [a, b, c], "out": res.stdout, "rc": res.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
