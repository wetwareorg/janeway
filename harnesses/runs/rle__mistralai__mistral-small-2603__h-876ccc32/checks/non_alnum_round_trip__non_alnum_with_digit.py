import json, os, sys, importlib.util

SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

input_str = "a1!"
encoded = rle.encode(input_str)
decoded = rle.decode(encoded)
if decoded != input_str:
    print(json.dumps({"verdict": "fail", "witness": {"input": input_str, "encoded": encoded, "decoded": decoded}}))
    sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "tested a1!"}))