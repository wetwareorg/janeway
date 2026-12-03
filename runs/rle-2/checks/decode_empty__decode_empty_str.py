import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
p = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
got = m.decode("")
if got != "":
    print(json.dumps({"verdict": "fail", "witness": got})); sys.exit(0)
r = subprocess.run([sys.executable, p, "decode"], input="", text=True, capture_output=True, check=True)
if r.stdout != "":
    print(json.dumps({"verdict": "fail", "witness": r.stdout})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 2}))
