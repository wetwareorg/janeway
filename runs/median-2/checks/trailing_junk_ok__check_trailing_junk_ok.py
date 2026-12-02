import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
junks = ["abc", ",2,3", ".9", " +", " -", "+2", "--3", " é", "\x00abc", " !@#"]
inputs = [f"{v}{j}" for v in [0, 1, -1, -2**31, 2**31 - 1] for j in junks]
for _ in range(200):
    nums = " ".join(str(rng.randint(-10000, 10000)) for _ in range(rng.randint(1, 25)))
    inputs.append(nums + rng.choice(junks))
for inp in inputs:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
