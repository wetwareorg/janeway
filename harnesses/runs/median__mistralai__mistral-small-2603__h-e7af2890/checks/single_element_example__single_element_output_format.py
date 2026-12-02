import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

result = subprocess.run(["./median"], input=b"5", stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if result.stdout.decode() != "5\n" or result.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": {"stdout": result.stdout.decode(), "code": result.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "single_ok"}))