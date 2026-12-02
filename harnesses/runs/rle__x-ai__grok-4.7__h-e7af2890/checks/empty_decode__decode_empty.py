import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
got = m.decode("")
if got != "":
    print(json.dumps({"verdict": "fail", "witness": {"got": got}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"got": ""}}))
