import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
import pathlib
prog_path = os.path.join(SRC, "median.c")
subprocess.run(["gcc", "-O2", "-o", "prog", prog_path], check=True)
res = subprocess.run(["./prog"], input="", capture_output=True, text=True)
if res.stderr == "median: no input\n" and res.returncode == 1:
    print(json.dumps({"verdict": "pass", "witness": ""}))
else:
    print(json.dumps({"verdict": "fail", "witness": "stderr:" + res.stderr + " exit:" + str(res.returncode)}))