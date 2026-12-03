import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

for inp in ["0a", "5", "00a"]:
    got = m.decode(inp)
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 3}))
