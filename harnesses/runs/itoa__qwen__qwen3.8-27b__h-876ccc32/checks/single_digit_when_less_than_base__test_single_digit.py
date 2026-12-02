import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
for base in range(2, 37):
    for n in range(base):
        r = subprocess.run(["./itoa", str(base), str(n)], capture_output=True, text=True)
        out = r.stdout.strip()
        if len(out) != 1:
            print(json.dumps({"verdict": "fail", "witness": {"n": n, "base": base, "got": out}}))
            sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "all n < base for bases 2..36"}))