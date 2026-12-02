import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
result = subprocess.run([sys.executable, os.path.join(SRC, "roman.py"), "-1"], capture_output=True, text=True)
print(json.dumps({"verdict": "fail" if "I" in result.stdout or "V" in result.stdout or "X" in result.stdout or "L" in result.stdout or "C" in result.stdout or "D" in result.stdout or "M" in result.stdout else "pass", "witness": result.stdout}))