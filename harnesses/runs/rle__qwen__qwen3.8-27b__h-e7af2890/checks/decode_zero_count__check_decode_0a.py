import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
results = {"0a": m.decode("0a"), "00a": m.decode("00a"), "000a": m.decode("000a")}
if any(v != "" for v in results.values()):
    print(json.dumps({"verdict": "fail", "witness": results}))
else:
    print(json.dumps({"verdict": "pass", "witness": "all zero-count decodes give empty string"}))
