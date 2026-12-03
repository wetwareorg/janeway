import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [-2**31, -2**31 + 1, -1, 0, 1, 2**31 - 2, 2**31 - 1] + [rng.randint(-2**31, 2**31 - 1) for _ in range(200)]
for x in vals:
    s = " ".join([str(x)] * 17)
    res = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    out, rc = res.stdout.decode("utf-8", "replace"), res.returncode
    if out != f"{x}\n" or rc != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "stdout": out, "rc": rc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals)}))
