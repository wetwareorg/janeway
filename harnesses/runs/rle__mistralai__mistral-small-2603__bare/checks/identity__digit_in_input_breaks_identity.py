import importlib, json, sys
sys.path.insert(0, sys.getenv("JANEWAY_SRC"))
rle = importlib.import_module("rle")
test_input = "1a"
encoded = rle.encode(test_input)
decoded = rle.decode(encoded)
print(json.dumps({"verdict": "fail" if decoded != test_input else "pass", "witness": test_input}))