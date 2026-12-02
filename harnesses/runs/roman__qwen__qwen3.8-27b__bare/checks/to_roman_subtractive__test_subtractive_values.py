import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
expected = {4: "IV", 9: "IX", 400: "CD", 900: "CM"}
results = {}
for n, exp in expected.items():
    got = mod.to_roman(n)
    results[n] = {"expected": exp, "got": got, "ok": got == exp}
failed = {k: v for k, v in results.items() if not v["ok"]}
if failed:
    print(json.dumps({"verdict": "fail", "witness": failed}))
else:
    print(json.dumps({"verdict": "pass", "witness": results}))