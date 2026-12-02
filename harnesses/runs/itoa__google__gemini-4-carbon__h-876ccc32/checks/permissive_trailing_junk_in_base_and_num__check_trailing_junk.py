import json, os, random, string, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
rng = random.Random(0)
pairs = [("e2", "e3"), ("E10", "E-2"), ("x1", "x9"), ("p2", "f"), ("xyz", "abc"), ("α", "β")]
for _ in range(200):
    s0 = rng.choice(string.ascii_letters) + "".join(rng.choice(string.ascii_letters + string.digits + "-+") for _ in range(rng.randint(0, 10)))
    s1 = rng.choice(string.ascii_letters) + "".join(rng.choice(string.ascii_letters + string.digits + "-+") for _ in range(rng.randint(0, 10)))
    pairs.append((s0, s1))
for x0, x1 in pairs:
    res = subprocess.run(["./prog", "16" + x0, "255" + x1], capture_output=True, text=True)
    if res.returncode != 0 or res.stdout != "ff\n":
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "rc": res.returncode, "out": res.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
