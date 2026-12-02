import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    val = m.from_roman("IIII")
    emitted = m.to_roman(val)
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": type(e).__name__}))
else:
    if val != 4 or emitted == "IIII":
        print(json.dumps({"verdict": "fail", "witness": {"val": val, "emitted": emitted}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": {"val": val, "emitted": emitted}}))
