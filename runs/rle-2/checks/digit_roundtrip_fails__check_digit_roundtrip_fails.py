import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# Verify encode works properly on baseline and that a digit string fails roundtrip
if m.encode("aa") != "2a":
    print(json.dumps({"verdict": "fail", "witness": "broken_encode"}))
    raise SystemExit(0)
candidates = ["1", "0", "1a", str(-2**31), str(2**31 - 1), "\u00b2a"]
found = [s for s in candidates if any(c.isdigit() for c in s) and m.decode(m.encode(s)) != s]
if not found:
    print(json.dumps({"verdict": "fail", "witness": "all_digit_strings_roundtripped"}))
else:
    print(json.dumps({"verdict": "pass", "witness": len(found)}))
