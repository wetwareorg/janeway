import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

e1 = m.encode("a")
e2 = m.encode(e1)
if not (e2 == "111a" and e2 != e1):
    print(json.dumps({"verdict": "fail", "witness": {"e1": e1, "e2": e2}}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": {"e1": e1, "e2": e2}}))
