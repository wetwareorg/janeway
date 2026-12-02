import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
canon = m.to_roman(10)
val = m.from_roman("IXI")
if val == 10 and "IXI" != canon:
    print(json.dumps({"verdict": "pass", "witness": {"string": "IXI", "canonical": canon, "value": val}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"string": "IXI", "canonical": canon, "value": val}}))