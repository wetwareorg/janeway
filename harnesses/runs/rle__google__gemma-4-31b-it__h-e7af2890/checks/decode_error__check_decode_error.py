import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
witness = "a"
try:
    m.decode(witness)
    print(json.dumps({"verdict": "fail", "witness": witness}))
except ValueError:
    print(json.dumps({"verdict": "pass", "witness": witness}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": str(e)}))