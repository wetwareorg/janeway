import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
res = subprocess.run(["./prog"], input="2147483647 -1 0", capture_output=True, text=True)
# Correct sorted: [-1, 0, 2147483647], median: 0
if res.stdout.strip() == "0":
    print(json.dumps({"verdict": "pass", "witness": "2147483647 -1 0"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "2147483647 -1 0"}))