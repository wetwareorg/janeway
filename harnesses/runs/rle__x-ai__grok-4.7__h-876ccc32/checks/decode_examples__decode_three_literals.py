import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("3a1b", "aaab"), ("10a", "a" * 10), ("0a", "")]
for s, exp in cases:
    got = m.decode(s)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "exp": exp}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(cases)}}))
