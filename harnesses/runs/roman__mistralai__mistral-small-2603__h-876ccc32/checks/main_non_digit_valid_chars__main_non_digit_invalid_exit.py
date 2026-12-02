import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
result = subprocess.run([sys.executable, os.path.join(SRC, "roman.py"), "IV"], capture_output=True)
exit_ok = result.returncode == 0
print(json.dumps({"verdict": "fail" if not exit_ok else "pass", "witness": result.returncode}))