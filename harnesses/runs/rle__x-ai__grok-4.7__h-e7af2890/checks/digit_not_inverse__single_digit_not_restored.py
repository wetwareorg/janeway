import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = list("0123456789") + ["10", "a1", "1a", "00", "\u00b2"]
found = None
for s in cases:
    got = m.decode(m.encode(s))
    if got != s:
        found = {"s": s, "enc": m.encode(s), "got": got}
        break
if found is None:
    print(json.dumps({"verdict": "fail", "witness": {"all_restored": cases}}))
else:
    print(json.dumps({"verdict": "pass", "witness": found}))
