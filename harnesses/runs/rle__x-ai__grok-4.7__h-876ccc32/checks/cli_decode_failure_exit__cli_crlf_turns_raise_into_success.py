import json, os, sys, subprocess, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
raw = "3a\r\n"
try:
    m.decode(raw)
    raised = False
except Exception:
    raised = True
if not raised:
    raise SystemExit("expected library decode to raise")
p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "other"], input=raw.encode("utf-8"), capture_output=True)
if p.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"argv": "other", "stdin": "3a\\r\\n", "code": p.returncode, "stdout": p.stdout.decode("utf-8", "replace")}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": 1}}))
