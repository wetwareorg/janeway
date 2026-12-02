import importlib.util, os, json

src_dir = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("wrap", os.path.join(src_dir, "wrap.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

result = mod.fill("a\t\t\tb", 2)
expected = "a b"
if result == expected:
    print(json.dumps({"verdict": "pass", "witness": {"width": 2, "result": result}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"width": 2, "expected": expected, "actual": result}}))
