import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
for inp, exp in [("1 2", "1\n"), ("-1 0", "0\n"), ("1.9", "1\n")]:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = p.stdout.decode("utf-8", "replace")
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "out": out, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 3}))
