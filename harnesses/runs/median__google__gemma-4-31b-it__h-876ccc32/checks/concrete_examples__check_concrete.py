import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [("1 2 3", "2\n"), ("1 2 3 4", "2\n"), ("10 20", "15\n")]
for inp, exp in cases:
    res = subprocess.run(["./prog"], input=inp, capture_output=True, text=True)
    if res.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": inp})); exit()
print(json.dumps({"verdict": "pass", "witness": 3}))