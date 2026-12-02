import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
r1 = subprocess.run(["./itoa", "10", "-5"], capture_output=True, text=True)
r2 = subprocess.run(["./itoa", "2", "-1"], capture_output=True, text=True)
if r1.stdout != "-5\n":
    print(json.dumps({"verdict": "fail", "witness": {"case": "-5 base10", "got": repr(r1.stdout)}}))
    sys.exit(0)
if r2.stdout != "-1\n":
    print(json.dumps({"verdict": "fail", "witness": {"case": "-1 base2", "got": repr(r2.stdout)}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": ["-5/10=-5", "-1/2=-1"]}))