import json, os, subprocess, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
script = os.path.join(SRC, "rle.py")
# Test encode mode
r = subprocess.run(["python3", script, "encode"], input="aaab", capture_output=True, text=True)
expected_encode = m.encode("aaab")
if r.stdout != expected_encode:
    print(json.dumps({"verdict": "fail", "witness": {"mode": "encode", "stdin": "aaab", "expected": expected_encode, "got": r.stdout}}))
else:
    # Test decode mode
    r2 = subprocess.run(["python3", script, "decode"], input="3a1b", capture_output=True, text=True)
    expected_decode = m.decode("3a1b")
    if r2.stdout != expected_decode:
        print(json.dumps({"verdict": "fail", "witness": {"mode": "decode", "stdin": "3a1b", "expected": expected_decode, "got": r2.stdout}}))
    else:
        # Test a non-encode, non-decode mode (should use decode)
        r3 = subprocess.run(["python3", script, "foo"], input="3a1b", capture_output=True, text=True)
        if r3.stdout != expected_decode:
            print(json.dumps({"verdict": "fail", "witness": {"mode": "foo", "stdin": "3a1b", "expected": expected_decode, "got": r3.stdout}}))
        else:
            print(json.dumps({"verdict": "pass", "witness": "encode, decode, and foo modes all correct"}))
