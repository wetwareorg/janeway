import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
p = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for inp, exp in [("2a3", "aa"), ("2a2a", "aaaa")]:
    got = m.decode(inp)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": [inp, got]})); sys.exit(0)
    r = subprocess.run([sys.executable, p, "decode"], input=inp, text=True, capture_output=True, check=True)
    if r.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": [inp, r.stdout]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
