import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
a, b = m.decode("12"), m.decode("1a2")
if a != "" or b != "a":
    print(json.dumps({"verdict": "fail", "witness": {"12": a, "1a2": b}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"12": a, "1a2": b, "99": m.decode("99")}}))
