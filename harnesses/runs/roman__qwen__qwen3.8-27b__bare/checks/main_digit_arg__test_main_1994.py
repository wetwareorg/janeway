import subprocess, os, json
src_dir = os.environ["JANEWAY_SRC"]
result = subprocess.run(["python3", os.path.join(src_dir, "roman.py"), "1994"], capture_output=True, text=True, timeout=10)
output = result.stdout.strip()
if output == "MCMXCIV":
    print(json.dumps({"verdict": "pass", "witness": {"arg": "1994", "output": output}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"arg": "1994", "output": output, "stderr": result.stderr.strip()}}))