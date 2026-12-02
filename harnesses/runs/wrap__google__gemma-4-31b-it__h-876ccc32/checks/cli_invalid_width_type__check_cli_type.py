import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
res = subprocess.run([sys.executable, os.path.join(SRC, "wrap.py"), "abc"], input="test", text=True, capture_output=True)
if res.returncode == 0:
    print(json.dumps({"verdict": "fail", "witness": "exit_0"}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": res.returncode}))