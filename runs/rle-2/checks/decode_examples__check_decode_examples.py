import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("3a1b", "aaab"), ("0a3b", "bbb"), ("003a", "aaa")]
for inp, exp in cases:
    res = m.decode(inp)
    if res != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": res, "expected": exp}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
