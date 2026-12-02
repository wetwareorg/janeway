import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
for arg in ["abc", "3.5", "", "-x"]:
    r = subprocess.run([sys.executable, os.path.join(SRC, "wrap.py"), arg],
                       input="hello world\n", capture_output=True, text=True)
    if r.returncode == 0:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "stdout": r.stdout, "stderr": r.stderr}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "args abc, 3.5, empty, -x all gave non-zero exit"}))
