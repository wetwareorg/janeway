import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

# Check zero in base 10 after potential overflow in prior run
result = subprocess.run(["./itoa", "10", "0"], capture_output=True, text=True)
output = result.stdout.strip()
if output != "0":
    print(json.dumps({"verdict": "fail", "witness": {"input": 0, "base": 10, "expected": "0", "actual": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "zero conversion holds"}))