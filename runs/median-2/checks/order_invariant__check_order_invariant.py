import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
ws = [" ", "  ", "\n", "\t", "\r\n", " \t\n "]
for i in range(220):
    k = 0 if i == 0 else rng.choice([1, 2, 3, 4, 16, 17, 33])
    arr = [rng.randint(-1000000000, 1000000000) for _ in range(k)]
    arr2 = list(arr)
    rng.shuffle(arr2)
    s0 = " ".join(map(str, arr))
    parts = [(f"+{v:04d}" if v >= 0 and rng.random() < 0.5 else str(v)) for v in arr2]
    s1 = "".join(p + rng.choice(ws) for p in parts) + (" trailing" if rng.random() < 0.4 else "")
    o0 = subprocess.run(["./prog"], input=s0.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
    o1 = subprocess.run(["./prog"], input=s1.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
    if o0 != o1:
        print(json.dumps({"verdict": "fail", "witness": {"s0": s0, "s1": s1, "o0": o0.decode(), "o1": o1.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 220}))
