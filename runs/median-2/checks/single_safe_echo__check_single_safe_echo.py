import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [-1000000, -999999, -2, -1, 0, 1, 2, 999999, 1000000] + [rng.randint(-1000000, 1000000) for _ in range(250)]
for x in vals:
    s = str(x)
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    exp = f"{x}\n".encode("utf-8")
    if p.returncode != 0 or p.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "out": p.stdout.decode("utf-8", "replace"), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals)}))
