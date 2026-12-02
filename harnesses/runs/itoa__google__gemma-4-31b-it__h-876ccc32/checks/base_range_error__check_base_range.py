import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)

for base in ["1", "37", "0", "-1"]:
    res = subprocess.run(["./prog", base, "10"], capture_output=True, text=True)
    if res.returncode != 2 or res.stderr != "itoa: base must be 2..36\n":
        print(json.dumps({"verdict": "fail", "witness": base}))
        exit()
print(json.dumps({"verdict": "pass", "witness": 4}))