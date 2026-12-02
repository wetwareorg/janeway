import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
def run(s):
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")
rc0, out0, err0 = run("")
if not (out0 == "" and err0 == "median: no input\n" and rc0 == 1):
    print(json.dumps({"verdict": "fail", "witness": {"in": "", "rc": rc0, "out": out0, "err": err0}})); raise SystemExit(0)
for inp, exp in [("2 1 3", "2\n"), ("1 2", "1\n"), ("-3 -2", "-2\n")]:
    rc, out, err = run(inp)
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"in": inp, "out": out, "exp": exp}})); raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
