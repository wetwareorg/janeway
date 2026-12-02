import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
r = subprocess.run(["python3", os.path.join(SRC, "roman.py"), "1994"], capture_output=True, text=True)
if r.returncode != 0:
    print(json.dumps({"verdict": "fail", "witness": {"arg": "1994", "stderr": r.stderr.strip()}}))
else:
    out = r.stdout.strip()
    if out != "MCMXCIV":
        print(json.dumps({"verdict": "fail", "witness": {"arg": "1994", "expected": "MCMXCIV", "got": out}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "stdout == MCMXCIV"}))