import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [
    ("1 3 2", "  \t\n1\r\n\v\f3   2  \n"),
    ("2000000000 -2000000000 0", "  0\n2000000000\t-2000000000  "),
]
ws_chars = [" ", "\t", "\n", "\r", "\v", "\f"]
for _ in range(200):
    arr = [rng.randint(-2**31, 2**31 - 1) for _ in range(rng.randint(1, 25))]
    s0 = " ".join(map(str, arr))
    arr2 = rng.sample(arr, len(arr))
    sep = lambda: "".join(rng.choice(ws_chars) for _ in range(rng.randint(1, 4)))
    s1 = sep() + sep().join(map(str, arr2)) + sep()
    pairs.append((s0, s1))
for s0, s1 in pairs:
    p0 = subprocess.run(["./prog"], input=s0.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    p1 = subprocess.run(["./prog"], input=s1.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    o0 = p0.stdout.decode("utf-8", errors="replace")
    o1 = p1.stdout.decode("utf-8", errors="replace")
    if o0 != o1 or p0.returncode != p1.returncode:
        print(json.dumps({"verdict": "fail", "witness": {"s0": s0, "s1": s1, "o0": o0, "o1": o1}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
