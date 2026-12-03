import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert hasattr(m, "encode")
payloads = ["", "a", "3a1b", "0", "\n", "\u00e9"]
for t in payloads:
    p = subprocess.run([sys.executable, script], input=t.encode("utf-8"), capture_output=True)
    if p.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"text": t, "rc": p.returncode}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(payloads)}))
