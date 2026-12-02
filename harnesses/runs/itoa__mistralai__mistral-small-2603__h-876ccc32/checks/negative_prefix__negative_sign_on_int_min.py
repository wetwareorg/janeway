import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

result = subprocess.run(["./itoa", "10", str(-2147483648)], capture_output=True, text=True)
output = result.stdout.strip()
if not output.startswith('-'):
    print(json.dumps({"verdict": "fail", "witness": {"input": -2147483648, "base": 10, "output": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "negative sign present"}))