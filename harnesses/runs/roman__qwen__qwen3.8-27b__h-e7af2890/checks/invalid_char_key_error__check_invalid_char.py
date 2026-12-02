import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for s in ["A", "1", " ", "z", "IXZ"]:
    try:
        m.from_roman(s)
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "msg": "no exception"}}))
        break
    except KeyError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "msg": f"got {type(e).__name__} not KeyError"}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all invalid chars raised KeyError"}))