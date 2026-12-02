import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)

for args in [[], ["10"], ["10", "100"]]:
    res = subprocess.run(["./prog"] + args, capture_output=True, text=True)
    if res.returncode != 2 or res.stderr != "usage: itoa BASE N\n":
        print(json.dumps({"verdict": "fail", "witness": args}))
        exit()
print(json.dumps({"verdict": "pass", "witness": 3}))