import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

got = m.decode("10a")
if got != "aaaaaaaaaa":
    print(json.dumps({"verdict": "fail", "witness": {"got": got}}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": got}))
