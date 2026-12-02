import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
r = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "encode"], input="aaab", capture_output=True, text=True)
if r.stdout != "3a1b":
    print(json.dumps({"verdict": "fail", "witness": {"stdout_repr": repr(r.stdout), "exit": r.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "stdout is exactly '3a1b'"}))
