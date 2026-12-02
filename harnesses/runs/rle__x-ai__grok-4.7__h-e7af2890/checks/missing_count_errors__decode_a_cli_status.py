import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
raised = False
try:
    m.decode("a")
except ValueError:
    raised = True
p = subprocess.run([sys.executable, path, "decode"], input="a", capture_output=True, text=True)
if not raised or p.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"raised": raised, "code": p.returncode, "err": p.stderr[-200:]}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"raised": True, "code": p.returncode}}))
