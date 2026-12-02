import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = ["", " ", "\t\n\r", "abc", "+", "-", "+x", "-x", ".5", "--1", "++1", "x 123", "\u00e9 42", "\uff11"]
rng = random.Random(0)
alpha = "abcdefghijklmnopqrstuvwxyz!@#$%^&*()_=[]{}|;:',.<>?/~` \t\n"
for _ in range(200):
    s = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 20)))
    cases.append(s)
for c in cases:
    p = subprocess.run(["./prog"], input=c.encode("utf-8"), capture_output=True)
    if p.returncode != 1 or p.stderr != b"median: no input\n" or p.stdout != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": c, "rc": p.returncode, "out": p.stdout.decode("utf-8", "replace"), "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
