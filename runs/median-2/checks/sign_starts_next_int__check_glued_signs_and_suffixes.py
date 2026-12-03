import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def run_prog(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")

if run_prog("5+100") != (0, "52\n"):
    print(json.dumps({"verdict": "fail", "witness": "5+100"})); raise SystemExit
if run_prog("5abc") != (0, "5\n"):
    print(json.dumps({"verdict": "fail", "witness": "5abc"})); raise SystemExit

rng = random.Random(0)
for _ in range(205):
    a = rng.randint(-10000, 10000)
    b = rng.randint(0, 10000)
    op = rng.choice(["+", "-"])
    val_b = b if op == "+" else -b
    s = f"{a}{op}{b}"
    sm = a + val_b
    exp = f"{int(sm / 2)}\n"
    if run_prog(s) != (0, exp):
        print(json.dumps({"verdict": "fail", "witness": s})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": 207}))
