import json, os, subprocess, sys, random
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
rng = random.Random(0)
tests = ["42", "1 2 3", "-5 0 5", "100 200 300 400", "-1 -2 -3 -4 -5", "2147483647", "-2147483648"]
for _ in range(200):
    n = rng.randint(1, 20)
    tests.append(" ".join(str(rng.randint(-100000, 100000)) for _ in range(n)))
for t in tests:
    r = subprocess.run(["./median"], input=t, capture_output=True, text=True)
    if r.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": t}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} inputs tested"}))