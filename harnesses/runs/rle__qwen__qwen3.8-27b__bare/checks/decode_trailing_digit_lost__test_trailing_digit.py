import importlib, os, json
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
result = rle.decode("3")
if result == "":
    print(json.dumps({"verdict": "pass", "witness": "decode('3') == ''"}))
else:
    print(json.dumps({"verdict": "fail", "witness": f"decode('3') == {result!r}"}))