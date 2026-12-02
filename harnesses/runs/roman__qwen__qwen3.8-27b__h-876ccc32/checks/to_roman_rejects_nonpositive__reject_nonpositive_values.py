import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in [0, -1, -100, -2**31]:
    try:
        m.to_roman(n)
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "result": "no exception"}}))
        break
    except ValueError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "error": str(e)}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "0,-1,-100,-2**31 all raised ValueError"}))