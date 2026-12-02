import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
n = 3887
roman = src.to_roman(n)
back = src.from_roman(roman)
if back != n:
    print(json.dumps({"verdict": "fail", "witness": {"n": n, "to_roman": roman, "from_roman": back}}))
else:
    print(json.dumps({"verdict": "pass", "witness": n}))
