import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    m.wrap("hi", 0.5)
    print(json.dumps({"verdict": "fail", "witness": "0.5 did not raise"}))
    raise SystemExit
except ValueError as e:
    if str(e) != "width must be positive":
        print(json.dumps({"verdict": "fail", "witness": {"msg": str(e)}}))
        raise SystemExit
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"exc": type(e).__name__}}))
    raise SystemExit
try:
    got = m.wrap("a b", 2.5)
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"exc": type(e).__name__, "msg": str(e)}}))
    raise SystemExit
if got != ["a", "b"]:
    print(json.dumps({"verdict": "fail", "witness": {"got": got}}))
    raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"half": "raised", "two_five": got}}))
