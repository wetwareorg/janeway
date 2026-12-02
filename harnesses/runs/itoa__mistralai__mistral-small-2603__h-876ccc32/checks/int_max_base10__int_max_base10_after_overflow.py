import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

# Trigger potential overflow
subprocess.run(["./itoa", "2", str(-2147483648)], capture_output=True)
# Now check INT_MAX
result = subprocess.run(["./itoa", "10", "2147483647"], capture_output=True, text=True)
output = result.stdout.strip()
if output != "2147483647":
    print(json.dumps({"verdict": "fail", "witness": {"input": 2147483647, "base": 10, "expected": "2147483647", "actual": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "INT_MAX base 10 matches"}))