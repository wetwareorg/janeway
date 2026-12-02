import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
r1 = subprocess.run(["./itoa", "16", "255"], capture_output=True, text=True)
r2 = subprocess.run(["./itoa", "2", "5"], capture_output=True, text=True)
r3 = subprocess.run(["./itoa", "36", "35"], capture_output=True, text=True)
if r1.stdout != "ff\n":
    print(json.dumps({"verdict": "fail", "witness": {"case": "255 base16", "got": repr(r1.stdout)}}))
    sys.exit(0)
if r2.stdout != "101\n":
    print(json.dumps({"verdict": "fail", "witness": {"case": "5 base2", "got": repr(r2.stdout)}}))
    sys.exit(0)
if r3.stdout != "z\n":
    print(json.dumps({"verdict": "fail", "witness": {"case": "35 base36", "got": repr(r3.stdout)}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": ["255/16=ff", "5/2=101", "35/36=z"]}))