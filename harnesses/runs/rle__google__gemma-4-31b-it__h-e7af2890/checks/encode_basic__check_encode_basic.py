import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
witness = "aaab"
res = m.encode(witness)
if res == "3a1b":
    print(json.dumps({"verdict": "pass", "witness": witness}))
else:
    print(json.dumps({"verdict": "fail", "witness": witness}))