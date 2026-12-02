import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [0, 1, 7, 8, 9, 10, 77, 89, 2**31 - 1] + [rng.randint(0, 2**31 - 1) for _ in range(200)]
for x in vals:
    for prefix in ["+00", "+" + "0" * 500, "0000"]:
        inp = f"{prefix}{x}"
        p = subprocess.run(["./prog"], input=inp.encode(), capture_output=True)
        if p.stdout != f"{x}\n".encode() or p.stderr != b"" or p.returncode != 0:
            print(json.dumps({"verdict": "fail", "witness": {"input": inp[:30], "expected": x, "got": p.stdout.decode("utf-8", "replace")}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals) * 3}))