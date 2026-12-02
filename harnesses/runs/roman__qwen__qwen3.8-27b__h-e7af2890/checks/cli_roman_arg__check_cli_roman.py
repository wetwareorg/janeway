import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
r = subprocess.run(["python3", os.path.join(SRC, "roman.py"), "MCMXCIV"], capture_output=True, text=True)
if r.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": {"arg": "MCMXCIV", "stderr": r.stderr.strip()}}))
else:
    out = r.stdout.strip()
    if out != "1994":
        print(json.dumps({"verdict": "fail", "witness": {"arg": "MCMXCIV", "expected": "1994", "got": out}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "stdout == 1994"}))