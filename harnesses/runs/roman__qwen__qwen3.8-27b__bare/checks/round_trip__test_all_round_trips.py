import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
failures = []
for n in range(1, 4000):
    r = mod.to_roman(n)
    back = mod.from_roman(r)
    if back != n:
        failures.append({"n": n, "roman": r, "back": back})
        if len(failures) >= 5:
            break
if failures:
    print(json.dumps({"verdict": "fail", "witness": failures}))
else:
    print(json.dumps({"verdict": "pass", "witness": "all 3999 values round-trip correctly"}))