import importlib.util, os, json
spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    result = mod.from_roman("")
    if result == 0:
        print(json.dumps({"verdict": "pass", "witness": {"input": "", "result": result}}))
    else:
        print(json.dumps({"verdict": "fail", "witness": {"input": "", "result": result, "expected": 0}}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "", "error": str(e)}}))