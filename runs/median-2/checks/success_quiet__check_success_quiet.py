import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
inputs = ["0", "1", "-1", str(-2**31), str(2**31 - 1), "999999999999999999999", "1 abc", "+5 -3"]
for k in [1, 2, 15, 16, 17, 32, 33, 100]:
    inputs.append(" ".join(str(i) for i in range(k)))
for _ in range(200):
    n = rng.randint(1, 60)
    inputs.append(" ".join(str(rng.randint(-2**31, 2**31 - 1)) for _ in range(n)))
for inp in inputs:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    rc, err = p.returncode, p.stderr.decode("utf-8", "replace")
    if rc != 0 or err != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp[:80], "rc": rc, "err": err}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
