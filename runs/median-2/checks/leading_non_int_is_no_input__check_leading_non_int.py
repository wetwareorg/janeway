import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
prefixes = ["foo ", "bar ", "+", "-", ".5 ", "--1 ", "++1 ", "nan ", "inf ", "\u00e9 ", "x"]
suffixes = ["", "5", "0", "-2147483648", "2147483647", "1 2 3", "\u2603", " 42\n"]
trials = [p + s for p in prefixes for s in suffixes]
for _ in range(200):
    s = "".join(rng.choice("0123456789 -+abcdef\n\t") for _ in range(rng.randint(0, 30)))
    trials.append("foo " + s)
for inp in trials:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True, timeout=2)
    if r.returncode != 1 or r.stdout != b"" or r.stderr != b"median: no input\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": r.returncode, "out": r.stdout.decode("utf-8", "replace"), "err": r.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(trials)}))
