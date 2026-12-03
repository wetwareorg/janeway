import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [("1 3 2", "2\n"), ("1 2 3 4", "2\n"), ("1.9 100", "1\n")]
for inp, exp in cases:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    got = r.stdout.decode("latin1")
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": exp, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
