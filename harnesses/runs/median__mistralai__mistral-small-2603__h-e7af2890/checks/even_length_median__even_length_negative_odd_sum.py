import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# Input: -3 and -1; mathematical median is -2, but (-3 + -1)/2 in C is -2 (correct here)
# Try -1 and 0: (-1+0)/2 = 0 in C, but floor((-1+0)/2) = -1
input_data = "-1 0"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Expected median is -1 (floor of -0.5), but C outputs 0
if result.stdout.decode().strip() != "-1":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "negative_even"}))