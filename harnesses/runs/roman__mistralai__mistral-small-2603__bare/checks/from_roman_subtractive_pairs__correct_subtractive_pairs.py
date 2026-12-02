import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
if src.from_roman('IV') == 4 and src.from_roman('IX') == 9 and src.from_roman('XL') == 40:
    print(json.dumps({"verdict": "pass", "witness": "IV=4,IX=9,XL=40"}))
else:
    print(json.dumps({"verdict": "fail", "witness": "subtractive pairs failed"}))
