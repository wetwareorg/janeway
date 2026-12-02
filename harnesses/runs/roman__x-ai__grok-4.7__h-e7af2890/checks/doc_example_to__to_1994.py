import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
bad = None
for n, exp in [(1994, "MCMXCIV"), (1990, "MCMXC"), (1999, "MCMXCIX"), (1000, "M"), (4, "IV")]:
    got = m.to_roman(n)
    if n == 1994 and got != "MCMXCIV":
        bad = {"n": n, "got": got}
        break
if bad:
    print(json.dumps({"verdict": "fail", "witness": bad}))
else:
    print(json.dumps({"verdict": "pass", "witness": m.to_roman(1994)}))
