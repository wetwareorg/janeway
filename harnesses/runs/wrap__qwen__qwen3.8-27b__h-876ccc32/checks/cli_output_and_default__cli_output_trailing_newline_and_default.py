import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
r = subprocess.run([sys.executable, os.path.join(SRC, "wrap.py"), "5"],
                   input="hello world\n", capture_output=True, text=True)
expected = "hello\nworld\n"
if r.stdout != expected:
    print(json.dumps({"verdict": "fail", "witness": {"expected": repr(expected), "actual": repr(r.stdout)}}))
    sys.exit(0)
long_text = "word " * 20
r2 = subprocess.run([sys.executable, os.path.join(SRC, "wrap.py")],
                    input=long_text, capture_output=True, text=True)
lines = r2.stdout.rstrip("\n").split("\n")
max_len = max(len(l) for l in lines) if lines else 0
if max_len > 70:
    print(json.dumps({"verdict": "fail", "witness": {"max_line_len": max_len, "expected_max": 70}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "width=5 output correct, default wraps at <=70"}))
