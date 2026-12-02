import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
expected = [("1 3 2", "2\n"), ("1 2 3 4", "2\n"), ("-5 -1", "-3\n"), ("-3 -2", "-2\n")]
for inp, exp in expected:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = p.stdout.decode("utf-8", "replace")
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "out": out, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(expected)}))
