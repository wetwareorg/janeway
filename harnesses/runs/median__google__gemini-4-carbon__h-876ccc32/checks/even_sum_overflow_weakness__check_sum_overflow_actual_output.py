import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
p = subprocess.run(["./prog"], input=b"2000000000 2000000000\n", capture_output=True)
if p.stdout == b"2000000000\n":
    print(json.dumps({"verdict": "fail", "witness": p.stdout.decode("utf-8", "replace")}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": p.stdout.decode("utf-8", "replace")}))