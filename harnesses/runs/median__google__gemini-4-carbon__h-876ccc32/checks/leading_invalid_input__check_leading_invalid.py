import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["a", "abc 1 2 3", "+", "-", "+ a", "- b", "+-1", "--1", ".5", "\x00123", "\uff11", "nan", "inf"]
alpha = "abcdefghijklmnopqrstuvwxyz!@#$%^&*()_=[]{}|;:',.<>?/~`"
for _ in range(200):
    prefix = "".join(rng.choice(" \t\n") for _ in range(rng.randint(0, 4)))
    bad = rng.choice(alpha) + "".join(rng.choice(alpha + "0123456789 ") for _ in range(rng.randint(0, 15)))
    cases.append(prefix + bad)
for s in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    if p.stdout != b"" or p.stderr != b"median: no input\n" or p.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "rc": p.returncode, "out": p.stdout.decode("utf-8", "replace"), "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))