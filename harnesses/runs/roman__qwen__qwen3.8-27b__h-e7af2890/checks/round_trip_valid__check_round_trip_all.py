import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in range(1, 4000):
    r = m.from_roman(m.to_roman(n))
    if r != n:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "roman": m.to_roman(n), "got": r}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all 3999 round-trips correct"}))