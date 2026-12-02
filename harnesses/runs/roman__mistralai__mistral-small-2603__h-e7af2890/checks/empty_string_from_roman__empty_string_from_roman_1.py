import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

try:
    m.from_roman('')
    print(json.dumps({"verdict": "fail", "witness": "no exception raised"}))
except IndexError:
    print(json.dumps({"verdict": "pass", "witness": "IndexError raised"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": str(e)}))