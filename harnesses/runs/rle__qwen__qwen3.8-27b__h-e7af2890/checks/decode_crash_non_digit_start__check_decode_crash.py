import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
tests = ["a", "abc", "x", "hello", "a"*10, "z"*5, "!@#", "é"]
for t in tests:
    r = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "decode"], input=t, capture_output=True, text=True)
    if r.returncode == 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": t, "exit": r.returncode, "stdout": r.stdout}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} inputs all crashed"}))
