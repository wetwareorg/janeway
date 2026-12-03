import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

cases = [
    ("encode", "", ""),
    ("decode", "", ""),
    ("encode", "aaab", "3a1b"),
    ("decode", "3a1b", "aaab"),
    ("encode", "a", "1a"),
    ("encode", "ab", "1a1b"),
    ("encode", "aab", "2a1b"),
]
for fn, inp, exp in cases:
    got = getattr(m, fn)(inp)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"fn": fn, "in": inp, "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
