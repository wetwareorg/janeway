import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
fail = None
for s in ["mcmxciv", "Mcmxciv", "McMxCiV"]:
    try:
        got = m.from_roman(s)
    except Exception as e:
        fail = {"s": s, "err": type(e).__name__}
        break
    if s == "mcmxciv" and got != 1994:
        fail = {"s": s, "got": got}
        break
if fail:
    print(json.dumps({"verdict": "fail", "witness": fail}))
else:
    print(json.dumps({"verdict": "pass", "witness": m.from_roman("mcmxciv")}))
