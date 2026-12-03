import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
inputs = ["bar 5", "0", "1", "-5", "1 2 3", "1 2 3 4", "7+", "1.5"]
for _ in range(200):
    vals = [rng.randint(-10000, 10000) for _ in range(rng.randint(1, 25))]
    inputs.append(" ".join(str(v) for v in vals))
for x0 in inputs:
    r0 = subprocess.run(["./prog"], input=x0.encode("utf-8"), capture_output=True)
    r1 = subprocess.run(["./prog"], input=(x0 + " foo").encode("utf-8"), capture_output=True)
    if r1.stdout != r0.stdout or r1.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "out0": r0.stdout.decode("latin1"), "out1": r1.stdout.decode("latin1"), "rc1": r1.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
