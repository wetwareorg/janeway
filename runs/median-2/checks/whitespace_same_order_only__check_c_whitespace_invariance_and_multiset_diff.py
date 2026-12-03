import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def out(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")

if out("1 3 2") != out("  1\n\t3   2  "):
    print(json.dumps({"verdict": "fail", "witness": "1 3 2 whitespace"})); raise SystemExit
if out("2000000000 -2000000000 0") == out("-2000000000 2000000000 0"):
    print(json.dumps({"verdict": "fail", "witness": "multiset order equal"})); raise SystemExit

rng = random.Random(0)
ws_chars = [" ", "\t", "\n", "\r", "\v", "\f"]
for _ in range(205):
    k = rng.randint(1, 40)
    vals = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(k)]
    s1 = " ".join(vals)
    sep = lambda: "".join(rng.choice(ws_chars) for _ in range(rng.randint(1, 5)))
    s2 = sep() + "".join(v + sep() for v in vals)
    if out(s1) != out(s2):
        print(json.dumps({"verdict": "fail", "witness": [s1, s2]})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": 207}))
