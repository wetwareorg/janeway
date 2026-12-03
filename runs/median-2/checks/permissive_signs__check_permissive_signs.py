import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
r1 = subprocess.run(["./prog"], input=b"+7", capture_output=True)
r2 = subprocess.run(["./prog"], input=b"  -4", capture_output=True)
r3 = subprocess.run(["./prog"], input=b"+", capture_output=True)
if r1.stdout != b"7\n":
    print(json.dumps({"verdict": "fail", "witness": {"input": "+7", "got": r1.stdout.decode("latin1")}}))
elif r2.stdout != b"-4\n":
    print(json.dumps({"verdict": "fail", "witness": {"input": "  -4", "got": r2.stdout.decode("latin1")}}))
elif r3.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"input": "+", "rc": r3.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": 3}))
