import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
if src.from_roman('III') == 3 and src.from_roman('VII') == 7:
    print(json.dumps({"verdict": "pass", "witness": "III=3,VII=7"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "additive examples failed"}))
