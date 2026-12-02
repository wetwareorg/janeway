import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("aaab", "3a1b"), ("a", "1a"), ("", "")]
for s, exp in cases:
    got = m.encode(s)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "exp": exp}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(cases)}}))
