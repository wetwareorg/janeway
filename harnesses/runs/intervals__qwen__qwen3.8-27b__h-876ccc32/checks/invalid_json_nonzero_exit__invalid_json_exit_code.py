import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
bad_inputs = ["not json", "{bad", "[1,", '"unclosed"', "null", "42", "true"]
for inp in bad_inputs:
    r = subprocess.run(["node", js, inp], capture_output=True, text=True)
    if r.returncode == 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "exit": 0, "stdout": r.stdout.strip()}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"{len(bad_inputs)} invalid inputs all exited non-zero"}))