import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

result = subprocess.run(["./itoa", "10", "-42"], capture_output=True, text=True)
output = result.stdout.strip()
if output != "-42":
    print(json.dumps({"verdict": "fail", "witness": {"input": -42, "base": 10, "expected": "-42", "actual": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "-42 base 10 is -42"}))