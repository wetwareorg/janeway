import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["", " ", "\n\t\r", "foo\n", "+", "-", ".5", "+-1", "--2", "\u00e9 1", "\uff11", "abc 123", "!@#"]
alpha = "abcdefghijklmnopqrstuvwxyz \t\n+-._!@#\u03b1\u4e2d"
for _ in range(200):
    s = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 30)))
    if not any(c.isdigit() for c in s):
        cases.append(s)
for s in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    if p.returncode != 1 or p.stderr != b"median: no input\n" or p.stdout != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "rc": p.returncode, "out": p.stdout.decode("utf-8", "replace"), "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
