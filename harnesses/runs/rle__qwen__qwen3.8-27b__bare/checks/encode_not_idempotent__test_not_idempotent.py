import importlib, os, json
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
once = rle.encode("a")
twice = rle.encode(once)
if twice != once:
    print(json.dumps({"verdict": "pass", "witness": f"encode('a')={once!r}, encode(encode('a'))={twice!r}"}))
else:
    print(json.dumps({"verdict": "fail", "witness": f"encode is idempotent on 'a': both give {once!r}"}))