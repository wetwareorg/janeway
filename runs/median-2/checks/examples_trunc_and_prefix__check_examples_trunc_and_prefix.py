import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
expected = [("1 3 2", "2\n"), ("1 2", "1\n"), ("-4 -1", "-2\n"), ("1.5 9", "5\n")]
for inp, exp in expected:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    got = p.stdout.decode("utf-8", "replace")
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(expected)}))
