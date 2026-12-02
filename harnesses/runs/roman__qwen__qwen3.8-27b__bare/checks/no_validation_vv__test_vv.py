import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    result = mod.from_roman("VV")
    if result == 10:
        print(json.dumps({"verdict": "pass", "witness": {"input": "VV", "result": result}}))
    else:
        print(json.dumps({"verdict": "fail", "witness": {"input": "VV", "result": result, "expected": 10}}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "VV", "error": str(e)}}))