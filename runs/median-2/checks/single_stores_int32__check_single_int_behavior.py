import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def run_prog(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")

if run_prog("42") != (0, "42\n"):
    print(json.dumps({"verdict": "fail", "witness": "42"})); raise SystemExit
if run_prog("2147483648") != (0, "-2147483648\n"):
    print(json.dumps({"verdict": "fail", "witness": "2147483648"})); raise SystemExit

rng = random.Random(0)
cases = ["0", "-0", "+42", "-2147483648", "2147483647", "99999999999999999999999", "-99999999999999999999999", "  123\u03c0", "7abc"]
for _ in range(205):
    v = rng.randint(-10**22, 10**22)
    ws = rng.choice(["", " ", "\t\n"])
    sgn = "+" if (v >= 0 and rng.random() < 0.2) else ""
    suf = rng.choice(["", " ", "xyz", "\u2603"])
    cases.append(f"{ws}{sgn}{v}{suf}")

for c in cases:
    rc, out = run_prog(c)
    if rc != 0 or not out.endswith("\n"):
        print(json.dumps({"verdict": "fail", "witness": c})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases) + 2}))
