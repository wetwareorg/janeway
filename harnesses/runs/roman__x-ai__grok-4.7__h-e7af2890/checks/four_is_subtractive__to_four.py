import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
got = m.to_roman(4)
if got != "IV" or got == "IIII":
    print(json.dumps({"verdict": "fail", "witness": got}))
else:
    print(json.dumps({"verdict": "pass", "witness": got}))
