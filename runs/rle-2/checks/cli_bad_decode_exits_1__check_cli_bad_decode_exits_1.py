import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert hasattr(m, "decode")
modes = [["decode"], [""], ["foo"], ["-d"], ["decode", "encode"]]
payloads = ["a", "\n", "\r", " ", "\u2155", "abc"]
tried = 0
for argv in modes:
    for t in payloads:
        tried += 1
        p = subprocess.run([sys.executable, script] + argv, input=t.encode("utf-8"), capture_output=True)
        if p.returncode != 1:
            print(json.dumps({"verdict": "fail", "witness": {"argv": argv, "text": t, "rc": p.returncode}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))
