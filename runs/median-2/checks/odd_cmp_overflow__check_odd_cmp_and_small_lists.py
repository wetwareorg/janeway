import json, os, random, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)

def run_out(s):
    r = subprocess.run(["./prog"], input=s.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")

if run_out("1 3 2") != (0, "2\n"):
    print(json.dumps({"verdict": "fail", "witness": "1 3 2"})); raise SystemExit
if run_out("2000000000 -2000000000 0") != (0, "-2000000000\n"):
    print(json.dumps({"verdict": "fail", "witness": "2000000000 -2000000000 0"})); raise SystemExit

rng = random.Random(0)
tried = 2
for _ in range(205):
    k = 2 * rng.randint(0, 20) + 1
    arr = [rng.randint(-10**9, 10**9) for _ in range(k)]
    s = " ".join(map(str, arr))
    expected = f"{sorted(arr)[k // 2]}\n"
    if run_out(s) != (0, expected):
        print(json.dumps({"verdict": "fail", "witness": s})); raise SystemExit
    tried += 1
print(json.dumps({"verdict": "pass", "witness": tried}))
