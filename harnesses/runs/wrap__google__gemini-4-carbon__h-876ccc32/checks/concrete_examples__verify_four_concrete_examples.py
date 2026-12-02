import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
pairs = [
    (("a bb ccc dddd", 6), "a bb\nccc\ndddd"),
    (("hello\n\n  world", 20), "hello world"),
    (("supercalifragilistic a", 5), "supercalifragilistic\na"),
    (("x y z", 1), "x\ny\nz"),
]
for (text, w), exp in pairs:
    got = m.fill(text, w)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "got": got, "exp": exp}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))