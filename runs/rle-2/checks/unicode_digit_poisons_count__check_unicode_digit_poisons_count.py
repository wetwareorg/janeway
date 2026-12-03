import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
e = m.encode("²a")
if e != "1²1a":
    print(json.dumps({"verdict": "fail", "witness": {"encode": e}}))
else:
    try:
        d = m.decode(e)
        print(json.dumps({"verdict": "fail", "witness": {"decoded": d}}))
    except ValueError:
        print(json.dumps({"verdict": "pass", "witness": e}))
