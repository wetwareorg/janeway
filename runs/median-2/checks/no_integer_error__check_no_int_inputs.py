import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["", " ", "\n\t\r", "+", "-", "+a", "-b", ".1", "xyz", "\u00e9\u2603", "++1", "--1"]
for _ in range(200):
    s = "".join(rng.choice([" ", "\n", "a", "z", "_", ".", "@", "\u03b1"]) for _ in range(rng.randint(0, 20)))
    cases.append(s)
for c in cases:
    p = subprocess.run(["./prog"], input=c.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.stdout != b"" or p.stderr != b"median: no input\n" or p.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"input": c, "out": p.stdout.decode("latin1"), "err": p.stderr.decode("latin1"), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
