import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
enc_cases = [("aaab", "3a1b"), ("a", "1a"), ("ab", "1a1b"), ("aabbaa", "2a2b2a")]
for inp, exp in enc_cases:
    got = rle.encode(inp)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": [inp, got, exp]})); sys.exit(0)
if rle.decode("3a1b") != "aaab":
    print(json.dumps({"verdict": "fail", "witness": rle.decode("3a1b")})); sys.exit(0)
p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "encode"], input="aaab", text=True, capture_output=True)
if p.returncode != 0 or p.stdout != "3a1b":
    print(json.dumps({"verdict": "fail", "witness": [p.returncode, p.stdout]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 6}))
