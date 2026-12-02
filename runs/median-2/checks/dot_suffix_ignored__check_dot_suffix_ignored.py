import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [-2**31, -2**31 + 1, -1, 0, 1, 2**31 - 2, 2**31 - 1] + [rng.randint(-2**31, 2**31 - 1) for _ in range(250)]
for x in vals:
    p = subprocess.run(["./prog"], input=f"{x}.99".encode(), capture_output=True, timeout=2)
    if p.returncode != 0 or p.stdout.decode() != f"{x}\n":
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "out": p.stdout.decode(), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals)}))
