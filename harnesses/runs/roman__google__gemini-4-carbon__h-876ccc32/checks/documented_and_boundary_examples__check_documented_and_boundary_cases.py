import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [
    ("to_roman(1994)", lambda: m.to_roman(1994), "MCMXCIV"),
    ("from_roman('MCMXCIV')", lambda: m.from_roman("MCMXCIV"), 1994),
    ("to_roman(1)", lambda: m.to_roman(1), "I"),
    ("to_roman(3999)", lambda: m.to_roman(3999), "MMMCMXCIX"),
    ("from_roman('')", lambda: m.from_roman(""), 0),
]
for name, fn, expected in cases:
    try:
        got = fn()
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"case": name, "error": repr(e)}}))
        raise SystemExit(0)
    if got != expected or type(got) is not type(expected):
        print(json.dumps({"verdict": "fail", "witness": {"case": name, "got": got, "expected": expected}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
