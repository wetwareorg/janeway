import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
for inp in ["", "  \n\t", "abc"]:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    err = p.stderr.decode("utf-8", "replace")
    if p.returncode != 1 or err != "median: no input\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": p.returncode, "stderr": err}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 3}))
