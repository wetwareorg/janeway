import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

# Build the program
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# Test with a large odd-length sequence: 1,2,...,1001 (middle is 501)
input_data = " ".join(str(i) for i in range(1, 1002))
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Expected median is 501
if result.stdout.decode().strip() != "501":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "large_odd_length"}))