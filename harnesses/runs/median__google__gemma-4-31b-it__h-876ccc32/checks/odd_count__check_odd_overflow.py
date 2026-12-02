import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
# Sorted: -2147483648, 0, 2147483647. Median: 0
res = subprocess.run(["./prog"], input="2147483647 -2147483648 0", capture_output=True, text=True)
if res.stdout != "0\n":
    print(json.dumps({"verdict": "fail", "witness": "2147483647 -2147483648 0"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "2147483647 -2147483648 0"}))