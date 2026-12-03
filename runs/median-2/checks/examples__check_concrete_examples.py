import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
pairs = [("1 3 2", "2\n"), ("1 2", "1\n"), ("-3 -2", "-2\n")]
for inp, exp in pairs:
    p = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    got = p.stdout.decode("utf-8", errors="replace")
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "expected": exp, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
