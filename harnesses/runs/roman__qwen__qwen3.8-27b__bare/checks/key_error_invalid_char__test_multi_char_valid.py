import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    result = mod.from_roman("II")
    print(json.dumps({"verdict": "fail", "witness": {"input": "II", "expected": "KeyError", "got": result}}))
except KeyError:
    print(json.dumps({"verdict": "pass", "witness": {"input": "II", "raised": "KeyError"}}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "II", "expected": "KeyError", "got": type(e).__name__}}))