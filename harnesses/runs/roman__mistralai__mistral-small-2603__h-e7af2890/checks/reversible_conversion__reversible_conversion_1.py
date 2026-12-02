import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

fail = None
for n in range(1, 4000):
    r = m.to_roman(n)
    back = m.from_roman(r)
    if back != n:
        fail = {"n": n, "to_roman": r, "from_roman": back}
        break

print(json.dumps({"verdict": "fail" if fail else "pass", "witness": fail or len(range(1,4000))}))