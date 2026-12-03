import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

pairs = [("", ""), ("a", "1a"), ("ab", "1a1b"), ("aaab", "3a1b")]
for inp, exp in pairs:
    try:
        got = m.encode(inp)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "error": str(e)}}))
        raise SystemExit(0)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
