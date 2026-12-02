import json, os, subprocess, sys, random
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
rng = random.Random(0)
tests = ["0", "42", "-42", "1", "-1", "2147483647", "-2147483648"]
for _ in range(200):
    tests.append(str(rng.randint(-2**31, 2**31 - 1)))
for t in tests:
    r = subprocess.run(["./median"], input=t, capture_output=True, text=True)
    if r.stdout != t + "\n":
        print(json.dumps({"verdict": "fail", "witness": f"input={t}, got={repr(r.stdout)}"}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} single-element inputs"}))