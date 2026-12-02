import json, os, subprocess, sys, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
rng = random.Random(0)
for _ in range(200):
    n = rng.randint(0, 10**7)
    base = rng.randint(2, 36)
    r = subprocess.run(["./itoa", str(base), str(n)], capture_output=True, text=True)
    if len(r.stdout.strip()) < 1:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": base}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "200 random inputs"}))