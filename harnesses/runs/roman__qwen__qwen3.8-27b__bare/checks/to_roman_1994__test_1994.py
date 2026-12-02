import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
result = mod.to_roman(1994)
if result == "MCMXCIV":
    print(json.dumps({"verdict": "pass", "witness": {"input": 1994, "output": result}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"input": 1994, "output": result, "expected": "MCMXCIV"}}))