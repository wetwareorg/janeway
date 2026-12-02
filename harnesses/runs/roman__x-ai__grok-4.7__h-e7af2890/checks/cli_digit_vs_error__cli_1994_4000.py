import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "roman.py")
ok = subprocess.run([sys.executable, path, "1994"], capture_output=True, text=True)
bad = subprocess.run([sys.executable, path, "4000"], capture_output=True, text=True)
w = {"stdout": ok.stdout, "code": ok.returncode, "code4000": bad.returncode}
if ok.returncode != 0 or ok.stdout != "MCMXCIV\n" or bad.returncode == 0:
    print(json.dumps({"verdict": "fail", "witness": w}))
else:
    print(json.dumps({"verdict": "pass", "witness": w}))
