import json, os, sys, subprocess, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
raw = "\r"
exp = m.encode(raw)
p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "encode"], input=raw.encode("utf-8"), capture_output=True)
out = p.stdout.decode("utf-8", "replace")
if p.returncode != 0 or out != exp:
    print(json.dumps({"verdict": "fail", "witness": {"argv": "encode", "stdin": "\\r", "stdout": out, "expected": exp, "code": p.returncode}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": 1}}))
