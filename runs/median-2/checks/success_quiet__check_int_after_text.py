import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
candidates = [
    "foo 1",
    ".5 2",
    "+ 3",
    "0",
    "-1",
    "1 2",
    "-1000 1000",
    " ".join(str(i) for i in range(50))
]
for _ in range(200):
    vals = [rng.randint(-10000, 10000) for _ in range(rng.randint(1, 30))]
    s = " ".join(str(v) for v in vals)
    if len(s) < 500:
        candidates.append(s)
for inp in candidates:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    if r.returncode != 0 or r.stderr != b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": r.returncode, "stderr": r.stderr.decode("latin1")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
