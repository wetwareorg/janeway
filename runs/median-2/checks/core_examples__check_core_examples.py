import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [("1 3 2", "2\n"), ("1 2 3 4", "2\n"), ("9", "9\n")]
for inp, exp in cases:
    res = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    out = res.stdout.decode("utf-8", "replace")
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "stdout": out, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
