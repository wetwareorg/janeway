import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
try:
    e = rle.encode("")
    d = rle.decode("")
except Exception as ex:
    print(json.dumps({"verdict": "fail", "witness": str(ex)})); sys.exit(0)
if e != "" or d != "":
    print(json.dumps({"verdict": "fail", "witness": [e, d]})); sys.exit(0)
for mode in ("encode", "decode"):
    p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), mode], input="", text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != "":
        print(json.dumps({"verdict": "fail", "witness": [mode, p.returncode, p.stdout]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
