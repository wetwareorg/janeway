import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [("5 1 9\n", "5\n"), ("1 2 3 4\n", "2\n"), ("-2 -1\n", "-1\n"), ("10 20 30 abc\n", "20\n")]
for inp, exp in cases:
    p = subprocess.run(["./prog"], input=inp.encode(), capture_output=True)
    if p.stdout != exp.encode() or p.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": exp, "got": p.stdout.decode("utf-8", "replace"), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))