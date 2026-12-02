import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
for base in range(2, 37):
    r = subprocess.run(["./itoa", str(base), "0"], capture_output=True, text=True)
    if r.stdout.strip() != "0":
        print(json.dumps({"verdict": "fail", "witness": {"base": base, "got": r.stdout}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "all 35 bases tested"}))