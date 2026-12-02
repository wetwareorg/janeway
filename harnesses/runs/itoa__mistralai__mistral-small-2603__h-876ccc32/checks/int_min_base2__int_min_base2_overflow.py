import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

result = subprocess.run(["./itoa", "2", str(-2147483648)], capture_output=True, text=True)
output = result.stdout.strip()
expected = "-10000000000000000000000000000000"
if output != expected:
    print(json.dumps({"verdict": "fail", "witness": {"input": -2147483648, "base": 2, "expected": expected, "actual": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "INT_MIN base 2 matches"}))