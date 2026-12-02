import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in [0, -1, -100, 4000, 4001, 10**6]:
    try:
        m.to_roman(n)
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "msg": "no exception raised"}}))
        break
    except ValueError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "msg": f"wrong exception: {type(e).__name__}"}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all out-of-range inputs raised ValueError"}))