import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

# Input: 3 1 2; sorted should be [1,2,3]; median 2
input_data = "3 1 2"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if result.stdout.decode().strip() != "2":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "sort_ok"}))