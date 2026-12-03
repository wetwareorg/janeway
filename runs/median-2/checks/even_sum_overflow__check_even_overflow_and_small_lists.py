import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def run_out(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")

fixed = [
    ("1 2 3 4", "2\n"),
    ("2000000000 2000000000", "-147483648\n"),
    ("-2000000000 -2000000000", "147483648\n"),
]
for inp, exp in fixed:
    if run_out(inp) != (0, exp):
        print(json.dumps({"verdict": "fail", "witness": inp})); raise SystemExit

rng = random.Random(0)
for _ in range(205):
    k = 2 * rng.randint(1, 20)
    arr = [rng.randint(-10**9, 10**9) for _ in range(k)]
    s = " ".join(map(str, arr))
    sa = sorted(arr)
    sm = sa[k // 2 - 1] + sa[k // 2]
    q = int(sm / 2)
    if run_out(s) != (0, f"{q}\n"):
        print(json.dumps({"verdict": "fail", "witness": s})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": 208}))
