import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
p1 = subprocess.run(["./prog"], input=b"10 20 xyz 30", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
p2 = subprocess.run(["./prog"], input=b"xyz", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
out1 = p1.stdout.decode("utf-8", errors="replace")
if out1 != "15\n" or p1.returncode != 0 or p2.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"out1": out1, "rc1": p1.returncode, "rc2": p2.returncode}}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 2}))
