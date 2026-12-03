import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [0, 1, -1, -2**31, 2**31 - 1, 2**31, -2**31 - 1, 10**20, -10**20]
vals += [rng.randint(-2**31, 2**31 - 1) for _ in range(200)]
for v in vals:
    s = str(v)
    p = subprocess.run(["./prog"], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = p.stdout.decode("utf-8", errors="replace")
    if p.returncode != 0 or out != f"{v}\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "stdout": out, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals)}))
