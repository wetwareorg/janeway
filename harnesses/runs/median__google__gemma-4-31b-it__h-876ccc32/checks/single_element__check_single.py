import json, os, subprocess, random
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
for _ in range(200):
    x = rng.randint(-2**31, 2**31-1)
    res = subprocess.run(["./prog"], input=str(x), capture_output=True, text=True)
    if res.stdout != f"{x}\n" or res.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": x})); exit()
print(json.dumps({"verdict": "pass", "witness": 200}))