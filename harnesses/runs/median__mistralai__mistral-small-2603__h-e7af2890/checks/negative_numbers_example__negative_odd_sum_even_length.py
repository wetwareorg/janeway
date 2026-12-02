import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# Input: -3 -2 -1 0; sorted [-3,-2,-1,0]; median = (-2 + -1)/2 = -1.5 -> truncated to -1 in C
input_data = "-3 -2 -1 0"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Expected median is -2 if using floor, but C outputs -1
if result.stdout.decode().strip() != "-2":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "neg_even_ok"}))