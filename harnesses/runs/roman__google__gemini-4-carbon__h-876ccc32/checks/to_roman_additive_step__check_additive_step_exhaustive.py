import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in range(1, 3999):
    lhs = m.from_roman(m.to_roman(n + 1))
    rhs = m.from_roman(m.to_roman(n)) + 1
    if lhs != rhs:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "lhs": lhs, "rhs": rhs}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 3998}))
