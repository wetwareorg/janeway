import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in range(1, 4000):
    r = m.to_roman(n)
    back = m.from_roman(r)
    if back != n:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "roman": r, "back": back}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "tested 1..3999"}))