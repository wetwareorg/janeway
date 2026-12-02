import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
results = []
for val in [0, 4000]:
    try:
        mod.to_roman(val)
        results.append((val, "no error"))
    except ValueError:
        results.append((val, "ValueError"))
    except Exception as e:
        results.append((val, f"{type(e).__name__}"))
failed = [r for r in results if r[1] != "ValueError"]
if failed:
    print(json.dumps({"verdict": "fail", "witness": failed}))
else:
    print(json.dumps({"verdict": "pass", "witness": results}))