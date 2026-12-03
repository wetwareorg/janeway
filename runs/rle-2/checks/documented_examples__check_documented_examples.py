import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("aaab", "3a1b"), ("a", "1a"), ("", "")]
for inp, exp in cases:
    res = m.encode(inp)
    if res != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": res, "expected": exp}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
