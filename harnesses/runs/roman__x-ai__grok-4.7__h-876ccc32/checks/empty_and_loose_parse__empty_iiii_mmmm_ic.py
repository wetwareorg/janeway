import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
want = {"": 0, "IIII": 4, "MMMM": 4000, "IC": 99}
for s, n in want.items():
    got = m.from_roman(s)
    if got != n:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "want": n}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": want}))
