import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
expect = [
    ("hello world", 10, ["hello", "world"]),
    ("hello world", 11, ["hello world"]),
    ("aa bb", 4, ["aa", "bb"]),
    ("aa bb", 5, ["aa bb"]),
    ("a b c", 1, ["a", "b", "c"]),
    ("a bb ccc", 6, ["a bb", "ccc"]),
]
for text, w, want in expect:
    got = m.wrap(text, w)
    if got != want:
        print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "got": got}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(expect)}))
