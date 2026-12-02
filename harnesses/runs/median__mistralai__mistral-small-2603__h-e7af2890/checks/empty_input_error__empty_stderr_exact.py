import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

result = subprocess.run(["./median"], input=b"", stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if result.stderr.decode() != "median: no input\n" or result.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"stderr": result.stderr.decode(), "code": result.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "empty_input_ok"}))