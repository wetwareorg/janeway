import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
pairs = [("a   b\n\tc", "a b c"), ("x\ny", "x y")]
widths = [5, 6, 70, 2**31-1, 10**6]
n = 0
for text, expect in pairs:
    for w in widths:
        n += 1
        got = m.wrap(text, w)
        if got != [expect]:
            print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "got": got}}))
            raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
