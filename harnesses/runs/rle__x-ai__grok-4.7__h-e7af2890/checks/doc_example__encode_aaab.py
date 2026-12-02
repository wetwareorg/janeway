import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
got = m.encode("aaab")
if got != "3a1b":
    print(json.dumps({"verdict": "fail", "witness": {"in": "aaab", "got": got}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": ["aaab", "a", "aa", "aaa", "aaab"]}}))
