import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# INT_MAX is 2147483647; use 2000000000 and 2000000000
input_data = "2000000000 2000000000"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Expected median is 2000000000
if result.stdout.decode().strip() != "2000000000":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "two_large_ok"}))