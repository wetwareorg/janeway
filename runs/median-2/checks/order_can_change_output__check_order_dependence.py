import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def out(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        raise RuntimeError("non-zero exit")
    return r.stdout.decode("utf-8", errors="replace")

a = "2000000000 -2000000000 0"
b = "-2000000000 2000000000 0"
if out(a) == out(b):
    print(json.dumps({"verdict": "fail", "witness": [a, b, out(a)]})); raise SystemExit

rng = random.Random(0)
diffs = 1
for _ in range(200):
    vals = [rng.choice([-2**31, -2000000000, -1, 0, 1, 2000000000, 2**31 - 1]) for _ in range(5)]
    p1 = list(vals); p2 = list(vals)
    rng.shuffle(p1); rng.shuffle(p2)
    if out(" ".join(map(str, p1))) != out(" ".join(map(str, p2))):
        diffs += 1
print(json.dumps({"verdict": "pass", "witness": diffs}))
