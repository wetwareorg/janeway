import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

input_data = "7 7 7 7"
result = subprocess.run(["./median"], input=input_data.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if result.stdout.decode().strip() != "7":
    print(json.dumps({"verdict": "fail", "witness": input_data}))
else:
    print(json.dumps({"verdict": "pass", "witness": "dups_ok"}))