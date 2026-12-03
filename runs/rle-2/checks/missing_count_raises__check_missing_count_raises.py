import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

expected_msg = "invalid literal for int() with base 10: ''"
for inp in ["a", "2ab"]:
    try:
        got = m.decode(inp)
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "returned": got}}))
        raise SystemExit(0)
    except ValueError as e:
        if str(e) != expected_msg:
            print(json.dumps({"verdict": "fail", "witness": {"input": inp, "msg": str(e)}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 2}))
