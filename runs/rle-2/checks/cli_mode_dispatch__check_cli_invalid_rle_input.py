import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
rle_py = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", rle_py)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tests = ["", "3a1b", "0a", "aaab", "a", "1²1a"]
for x0 in tests:
    p1 = subprocess.run([sys.executable, rle_py, "encode"], input=x0, text=True, capture_output=True)
    if p1.returncode != 0 or p1.stdout != m.encode(x0):
        print(json.dumps({"verdict": "fail", "witness": {"mode": "encode", "input": x0, "rc": p1.returncode, "out": p1.stdout}}))
        break
    p2 = subprocess.run([sys.executable, rle_py, "xyz"], input=x0, text=True, capture_output=True)
    try:
        exp_dec = m.decode(x0)
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"mode": "xyz", "input": x0, "decode_error": type(exc).__name__, "cli_rc": p2.returncode}}))
        break
    if p2.returncode != 0 or p2.stdout != exp_dec:
        print(json.dumps({"verdict": "fail", "witness": {"mode": "xyz", "input": x0, "rc": p2.returncode, "out": p2.stdout, "expected": exp_dec}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(tests)}))
