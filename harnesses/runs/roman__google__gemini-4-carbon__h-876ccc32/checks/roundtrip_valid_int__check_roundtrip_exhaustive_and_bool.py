import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
candidates = [True] + list(range(1, 4000))
for n in candidates:
    try:
        r = m.from_roman(m.to_roman(n))
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "error": repr(e)}}))
        raise SystemExit(0)
    if r != n or type(r) is not int:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "got": r, "type": str(type(r))}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
