import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# Input: 1 2 3 a 4; should process [1,2,3] and output 2
input_data = "1 2 3 a 4"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if result.stdout.decode().strip() != "2":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "non_int_stop"}))