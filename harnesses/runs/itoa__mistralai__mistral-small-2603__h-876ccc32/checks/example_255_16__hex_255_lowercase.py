import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

result = subprocess.run(["./itoa", "16", "255"], capture_output=True, text=True)
output = result.stdout.strip()
if output != "ff":
    print(json.dumps({"verdict": "fail", "witness": {"input": 255, "base": 16, "expected": "ff", "actual": output}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "255 base 16 is ff"}))