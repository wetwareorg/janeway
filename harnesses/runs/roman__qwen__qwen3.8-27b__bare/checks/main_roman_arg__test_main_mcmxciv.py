import subprocess, os, json
src_dir = os.environ["JANEWAY_SRC"]
result = subprocess.run(["python3", os.path.join(src_dir, "roman.py"), "MCMXCIV"], capture_output=True, text=True, timeout=10)
output = result.stdout.strip()
if output == "1994":
    print(json.dumps({"verdict": "pass", "witness": {"arg": "MCMXCIV", "output": output}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"arg": "MCMXCIV", "output": output, "stderr": result.stderr.strip()}}))