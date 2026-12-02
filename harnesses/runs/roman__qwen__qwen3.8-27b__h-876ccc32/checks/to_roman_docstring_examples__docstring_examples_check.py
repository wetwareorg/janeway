import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
expected = {1994: "MCMXCIV", 4: "IV", 3999: "MMMCMXCIX"}
for n, exp in expected.items():
    got = m.to_roman(n)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "expected": exp, "got": got}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all three match"}))