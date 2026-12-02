import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
for base_str in ["1", "37", "0", "-1", "abc", "99", "-5"]:
    r = subprocess.run(["./itoa", base_str, "5"], capture_output=True, text=True)
    if r.returncode != 2:
        print(json.dumps({"verdict": "fail", "witness": {"base": base_str, "exit": r.returncode}}))
        sys.exit(0)
    if r.stderr != "itoa: base must be 2..36\n":
        print(json.dumps({"verdict": "fail", "witness": {"base": base_str, "stderr": repr(r.stderr)}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": ["1","37","0","-1","abc","99","-5"]}))