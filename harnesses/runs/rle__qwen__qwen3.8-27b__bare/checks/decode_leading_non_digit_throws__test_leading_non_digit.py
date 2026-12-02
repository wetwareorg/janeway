import importlib, os, json
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
try:
    rle.decode("a")
    print(json.dumps({"verdict": "fail", "witness": "decode('a') did not raise"}))
except ValueError:
    print(json.dumps({"verdict": "pass", "witness": "decode('a') raised ValueError"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": f"raised {type(e).__name__} instead: {e}"}))