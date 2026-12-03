import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
checks = [(m.encode("aaab"), "3a1b"), (m.decode("3a1b"), "aaab"), (m.encode("ab"), "1a1b")]
for got, exp in checks:
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": [got, exp]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 3}))
