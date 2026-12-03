import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
multisets = [
    [], [0], [1, 2], [1, 2, 3], [1, 2, 3, 4],
    list(range(17)), list(range(33))
]
for _ in range(200):
    k = rng.randint(1, 40)
    multisets.append([rng.randint(-100000, 100000) for _ in range(k)])
seps = [" ", "\n", "\t", "  \n "]
for ms in multisets:
    a = list(ms)
    b = list(ms)
    rng.shuffle(a)
    rng.shuffle(b)
    s0 = "".join(str(x) + rng.choice(seps) for x in a)
    s1 = "".join(rng.choice(seps) + str(x) for x in b)
    r0 = subprocess.run(["./prog"], input=s0.encode("utf-8"), capture_output=True)
    r1 = subprocess.run(["./prog"], input=s1.encode("utf-8"), capture_output=True)
    if r0.stdout != r1.stdout:
        print(json.dumps({"verdict": "fail", "witness": {"s0": s0, "s1": s1, "out0": r0.stdout.decode("latin1"), "out1": r1.stdout.decode("latin1")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(multisets)}))
