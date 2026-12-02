import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)

# Try INT_MIN first as it's the most likely to fail
res = subprocess.run(["./prog", "10", "-2147483648"], capture_output=True)
if res.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": "-2147483648"}))
    exit()

# Try random inputs
rng = random.Random(0)
for _ in range(200):
    base = str(rng.randint(2, 36))
    val = str(rng.randint(-2147483647, 2147483647))
    res = subprocess.run(["./prog", base, val], capture_output=True)
    if res.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": (base, val)}))
        exit()
print(json.dumps({"verdict": "pass", "witness": 201}))