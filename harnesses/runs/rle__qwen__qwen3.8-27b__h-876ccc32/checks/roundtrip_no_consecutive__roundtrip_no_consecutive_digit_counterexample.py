import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
x = "a1b"
assert all(x[i] != x[i+1] for i in range(len(x)-1)), "precondition violated"
encoded = m.encode(x)
decoded = m.decode(encoded)
if decoded != x:
    print(json.dumps({"verdict": "fail", "witness": {"input": x, "encoded": encoded, "decoded": decoded}}))
else:
    print(json.dumps({"verdict": "pass", "witness": x}))
