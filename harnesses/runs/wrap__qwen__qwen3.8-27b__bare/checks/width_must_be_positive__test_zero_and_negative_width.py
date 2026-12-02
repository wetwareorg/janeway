import importlib.util, os, json

src_dir = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("wrap", os.path.join(src_dir, "wrap.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

results = []
for w in [0, -1, -5]:
    try:
        mod.wrap("hello world", w)
        results.append((w, "no exception"))
    except ValueError:
        results.append((w, "ValueError"))
    except Exception as e:
        results.append((w, f"{type(e).__name__}: {e}"))

all_raised = all(r[1] == "ValueError" for r in results)
if all_raised:
    print(json.dumps({"verdict": "pass", "witness": results}))
else:
    print(json.dumps({"verdict": "fail", "witness": results}))
