import importlib, os, json
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
encoded = rle.encode("123")
decoded = rle.decode(encoded)
if decoded != "123":
    print(json.dumps({"verdict": "pass", "witness": f"encode('123')={encoded!r}, decode={decoded[:20]!r}..."}))
else:
    print(json.dumps({"verdict": "fail", "witness": "roundtrip unexpectedly succeeded"}))