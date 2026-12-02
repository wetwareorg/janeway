import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
expect = {1994: "MCMXCIV", 1: "I", 4: "IV", 9: "IX", 40: "XL", 90: "XC", 400: "CD", 900: "CM", 3999: "MMMCMXCIX"}
for n, s in expect.items():
    got = m.to_roman(n)
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "got": got, "want": s}}))
        sys.exit(0)
if m.from_roman("MCMXCIV") != 1994:
    print(json.dumps({"verdict": "fail", "witness": {"from": m.from_roman("MCMXCIV")}}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(expect)}))
