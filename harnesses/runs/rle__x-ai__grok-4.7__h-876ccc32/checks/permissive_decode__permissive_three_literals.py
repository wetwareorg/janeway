import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("01a", "a"), ("3a12", "aaa"), ("12", "")]
for s, exp in cases:
    try:
        got = m.decode(s)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "err": type(e).__name__}}))
        raise SystemExit
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "exp": exp}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(cases)}}))
