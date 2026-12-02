import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
for n in [1, 4, 9, 40, 90, 400, 900, 1994, 3888, 3999]:
    s = src.to_roman(n)
    if not s:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "output": s}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "non-empty for sampled inputs"}))
