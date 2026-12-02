import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
for arg in ["0", "00", " 0", "0x", "0abc"]:
    r = subprocess.run(["./itoa", "10", arg], capture_output=True, text=True)
    if r.stdout != "0\n":
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "got": repr(r.stdout)}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": ["0", "00", " 0", "0x", "0abc"]}))