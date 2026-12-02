import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [-1, -3, -5, -999997, -999999] + [rng.randrange(-999999, 0, 2) for _ in range(200)]
for x0 in vals:
    expected = f"{-((-x0) // 2)}\n".encode()
    for s in [f"0 {x0}\n", f"{x0} 0\n"]:
        p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
        if p.stdout != expected or p.returncode != 0:
            print(json.dumps({"verdict": "fail", "witness": {"input": s, "expected": expected.decode(), "got": p.stdout.decode("utf-8", "replace")}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals) * 2}))