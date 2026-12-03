import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("", ""), ("aaab", "3a1b"), ("aaba", "2a1b1a")]
for inp, exp in cases:
    got = m.encode(inp)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
