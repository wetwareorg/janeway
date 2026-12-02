import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
result = subprocess.run([sys.executable, os.path.join(SRC, "roman.py"), "4000"], capture_output=True)
print(json.dumps({"verdict": "fail" if result.returncode == 0 else "pass", "witness": result.returncode}))