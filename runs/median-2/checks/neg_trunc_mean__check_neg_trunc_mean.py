import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
pairs = [(-1, 0), (-2, 0), (-3, 0), (-1, -2), (-1000, 0), (-1000, -1000), (-1000, -999), (-999, 0)]
for _ in range(250):
    pairs.append((rng.randint(-1000, -1), rng.randint(-1000, 0)))
for x0, x1 in pairs:
    inp = f"{x0} {x1}"
    s = x0 + x1
    q = -((-s) // 2) if s < 0 else s // 2
    expected = f"{q}\n"
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    got = r.stdout.decode("latin1")
    if r.returncode != 0 or got != expected:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "expected": expected, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
