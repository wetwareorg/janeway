import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
if src.from_roman('I') == 1 and src.from_roman('V') == 5 and src.from_roman('X') == 10:
    print(json.dumps({"verdict": "pass", "witness": "I=1,V=5,X=10"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "basic mappings failed"}))
