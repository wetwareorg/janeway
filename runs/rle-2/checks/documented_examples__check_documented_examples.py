import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tests = [("encode", "aaab", "3a1b"), ("encode", "a", "1a"), ("decode", "3a1b", "aaab")]
for fn, arg, exp in tests:
    try:
        got = getattr(m, fn)(arg)
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"fn": fn, "arg": arg, "error": repr(exc)}})); raise SystemExit
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"fn": fn, "arg": arg, "got": got, "exp": exp}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(tests)}))
