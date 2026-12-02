import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
lower = mod.from_roman("mcmxciv")
upper = mod.from_roman("MCMXCIV")
if lower != upper:
    print(json.dumps({"verdict": "fail", "witness": {"lower": lower, "upper": upper}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"lower": lower, "upper": upper}}))