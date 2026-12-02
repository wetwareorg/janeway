import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

input_data = "2147483647 2147483647"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Expected median is 2147483647, but overflow may cause a different output
if result.stdout.decode().strip() != "2147483647":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "int_max_ok"}))