import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r1 = m.decode("")
r2 = m.encode("")
if r1 != "" or r2 != "":
    print(json.dumps({"verdict": "fail", "witness": {"decode_empty": r1, "encode_empty": r2}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "both empty"}))
