import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [
    ("1 3 2", "2\n"),
    ("1 2", "1\n"),
    ("-4 -1", "-2\n"),
    ("1.5 9", "1\n"),
]
for inp, expected in cases:
    res = subprocess.run(["./prog"], input=inp, text=True, capture_output=True)
    if res.stdout != expected:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": res.stdout, "expected": expected, "rc": res.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
