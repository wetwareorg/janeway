import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for w in [0, -1, -100, -2**31]:
    try:
        m.wrap("hello", w)
        print(json.dumps({"verdict": "fail", "witness": {"width": w, "error": "no exception raised"}}))
        sys.exit(0)
    except ValueError as e:
        if str(e) != "width must be positive":
            print(json.dumps({"verdict": "fail", "witness": {"width": w, "msg": str(e)}}))
            sys.exit(0)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"width": w, "error": type(e).__name__}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "widths 0,-1,-100,-2147483648 all raised ValueError with correct message"}))
