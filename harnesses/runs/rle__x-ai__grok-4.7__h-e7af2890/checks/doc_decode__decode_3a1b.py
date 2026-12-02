import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
got = m.decode("3a1b")
if got != "aaab":
    print(json.dumps({"verdict": "fail", "witness": {"in": "3a1b", "got": got}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"3a1b": got, "1a3b": m.decode("1a3b")}}))
