import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
a, b = m.decode("0a"), m.decode("01a")
if a != "" or b != "a":
    print(json.dumps({"verdict": "fail", "witness": {"0a": a, "01a": b}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"0a": a, "01a": b, "00a": m.decode("00a")}}))
