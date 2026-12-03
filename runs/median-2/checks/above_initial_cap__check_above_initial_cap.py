import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
inputs = [" ".join(["1"] * k) for k in range(17, 64)]
toks = ["1", "+1", "01"]
seps = [" ", "\n", "\t", "  "]
for _ in range(200):
    k = rng.randint(17, 63)
    s = "".join(rng.choice(toks) + rng.choice(seps) for _ in range(k))
    inputs.append(s)
for inp in inputs:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    if r.returncode != 0 or r.stdout != b"1\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp[:80], "rc": r.returncode, "out": r.stdout.decode("latin1")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
