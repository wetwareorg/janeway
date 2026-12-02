import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
val = mod.from_roman("IIII")
reconverted = mod.to_roman(val)
if reconverted != "IIII":
    print(json.dumps({"verdict": "pass", "witness": {"original": "IIII", "value": val, "reconverted": reconverted}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"original": "IIII", "value": val, "reconverted": reconverted}}))