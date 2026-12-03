import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
tails = ["abc", "abc 100000", "+abc 999", "-xyz 999", ".5 999", "++1 999", "--2 999", "\u0665 999", "!@# 42"]
for i in range(210):
    k = 1 if i == 0 else (20 if i == 1 else rng.randint(1, 25))
    x0 = " ".join(str(rng.randint(-1000000, 1000000)) for _ in range(k))
    x1 = tails[i % len(tails)]
    p0 = subprocess.run(["./prog"], input=x0.encode("utf-8"), capture_output=True)
    p1 = subprocess.run(["./prog"], input=f"{x0} {x1}".encode("utf-8"), capture_output=True)
    if p1.returncode != 0 or p1.stdout != p0.stdout or p0.stdout == b"":
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "out0": p0.stdout.decode(), "out1": p1.stdout.decode(), "rc": p1.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 210}))
