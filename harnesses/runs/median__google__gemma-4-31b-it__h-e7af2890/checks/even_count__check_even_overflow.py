import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
res = subprocess.run(["./prog"], input="2147483647 2147483647", capture_output=True, text=True)
# Correct median: 2147483647
if res.stdout.strip() == "2147483647":
    print(json.dumps({"verdict": "pass", "witness": "2147483647 2147483647"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "2147483647 2147483647"}))