import importlib, json, os
src = importlib.import_module(os.environ['JANEWAY_SRC'])
try:
    src.from_roman('')
    print(json.dumps({"verdict": "fail", "witness": "no exception"}))
except KeyError:
    print(json.dumps({"verdict": "pass", "witness": "KeyError on ''"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": type(e).__name__}))
