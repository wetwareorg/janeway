import importlib, json, sys
sys.path.insert(0, sys.getenv("JANEWAY_SRC"))
rle = importlib.import_module("rle")
result = rle.encode("")
print(json.dumps({"verdict": "pass" if result == "" else "fail", "witness": result}))