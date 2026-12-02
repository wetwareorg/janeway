import json, os, subprocess

SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)

# INT_MIN in base 2 should be 33 chars, but overflow may corrupt buffer
result = subprocess.run(["./itoa", "2", str(-2147483648)], capture_output=True, text=True)
output = result.stdout.strip()
if len(output) > 33:
    print(json.dumps({"verdict": "fail", "witness": {"input": -2147483648, "base": 2, "output": output, "length": len(output)}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "INT_MIN base 2 length <= 33"}))