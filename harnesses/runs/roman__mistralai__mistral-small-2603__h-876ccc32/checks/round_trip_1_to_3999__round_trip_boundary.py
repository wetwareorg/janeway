import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

fails = []
for n in [1, 4, 5, 9, 10, 40, 50, 90, 100, 400, 500, 900, 1000, 1994, 3999]:
    roman = m.to_roman(n)
    back = m.from_roman(roman)
    if back != n:
        fails.append((n, roman, back))

print(json.dumps({"verdict": "fail" if fails else "pass", "witness": fails if fails else len(range(1, 4000))}))