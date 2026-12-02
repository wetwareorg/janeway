import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
tests = ["0", "1", "-1", "42", "-42", "2147483647", "-2147483648", "123456789"]
for t in tests:
    r = subprocess.run(["./median"], input=t + "\n", capture_output=True, text=True)
    if r.stdout != t + "\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": t, "expected": t + "\\n", "got": r.stdout}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"tried {len(tests)} single-element inputs"}))
