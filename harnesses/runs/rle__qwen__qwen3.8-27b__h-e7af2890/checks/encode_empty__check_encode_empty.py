import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r1 = m.encode("")
r2 = m.decode("")
if r1 != "" or r2 != "":
    print(json.dumps({"verdict": "fail", "witness": {"encode_empty": r1, "decode_empty": r2}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "both empty"}))
