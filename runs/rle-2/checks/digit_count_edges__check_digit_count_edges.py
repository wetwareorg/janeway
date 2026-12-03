import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

checks = [
    ("encode_1", lambda: m.encode("1"), "11"),
    ("round_1", lambda: m.decode(m.encode("1")), ""),
    ("encode_sup2", lambda: m.encode("\u00b2"), "1\u00b2"),
    ("round_sup2", lambda: m.decode(m.encode("\u00b2")), ""),
    ("dec_0a1b", lambda: m.decode("0a1b"), "b"),
    ("dec_01a", lambda: m.decode("01a"), "a"),
    ("dec_10a", lambda: m.decode("10a"), "aaaaaaaaaa"),
]
for name, fn, exp in checks:
    try:
        got = fn()
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"check": name, "error": repr(e)}}))
        raise SystemExit(0)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"check": name, "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(checks)}))
