import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

# INT_MAX + 1 = -2147483648 (overflow)
proc = subprocess.run(
    ["./median"],
    input=b"2147483647 1",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=os.getcwd()
)

# Correct median should be (2147483647 + 1) / 2 = 1073741824
# But due to overflow, the program will compute (2147483647 + 1) = -2147483648
# Then -2147483648 / 2 = -1073741824
if proc.stdout.decode().strip() == "-1073741824":
    print(json.dumps({"verdict": "fail", "witness": {"input": "2147483647 1", "output": proc.stdout.decode().strip()}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "no overflow detected"}))
