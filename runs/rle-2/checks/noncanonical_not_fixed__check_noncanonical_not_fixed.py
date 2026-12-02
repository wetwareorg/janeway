import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
witnesses = ["1a1a", "02a", "0a", "1a9", "9"]
found = []
for x in witnesses:
    try:
        d = rle.decode(x)
        re_enc = rle.encode(d)
    except Exception:
        continue
    if re_enc != x:
        found.append((x, d, re_enc))
if not found or rle.encode(rle.decode("1a1a")) != "2a":
    print(json.dumps({"verdict": "fail", "witness": found})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(found)}))
