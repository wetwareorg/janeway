import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
dec_cases = [("0a", ""), ("00b", ""), ("02a", "aa"), ("10a", "a" * 10)]
for inp, exp in dec_cases:
    got = rle.decode(inp)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": [inp, got, exp]})); sys.exit(0)
got_enc = rle.encode("a" * 10)
if got_enc != "10a":
    print(json.dumps({"verdict": "fail", "witness": got_enc})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 5}))
