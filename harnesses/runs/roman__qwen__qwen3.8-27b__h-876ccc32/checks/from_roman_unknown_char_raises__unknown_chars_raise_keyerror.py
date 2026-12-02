import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
chars = ["A", "B", "Z", "1", "a", "\u00e9"]
for ch in chars:
    try:
        m.from_roman(ch)
        print(json.dumps({"verdict": "fail", "witness": {"char": ch, "result": "no exception"}}))
        break
    except KeyError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"char": ch, "error": type(e).__name__}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all 6 unknown chars raised KeyError"}))