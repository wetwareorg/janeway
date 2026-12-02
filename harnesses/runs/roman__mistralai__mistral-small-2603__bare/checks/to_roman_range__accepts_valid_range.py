import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
try:
    assert src.to_roman(1) == "I"
    assert src.to_roman(3999) == "MMMCMXCIX"
    print(json.dumps({"verdict": "pass", "witness": "1 and 3999"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": str(e)}))
