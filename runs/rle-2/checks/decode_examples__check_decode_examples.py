import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

pairs = [("", ""), ("1a", "a"), ("3a1b", "aaab")]
for inp, exp in pairs:
    try:
        got = m.decode(inp)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "error": str(e)}}))
        raise SystemExit(0)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
