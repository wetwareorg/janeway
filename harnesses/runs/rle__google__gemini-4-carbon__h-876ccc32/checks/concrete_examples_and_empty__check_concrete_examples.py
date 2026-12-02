import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
tests = [
    ("encode('')", rle.encode(""), ""),
    ("decode('')", rle.decode(""), ""),
    ("encode('aaab')", rle.encode("aaab"), "3a1b"),
    ("decode('3a1b')", rle.decode("3a1b"), "aaab"),
    ("decode('0a')", rle.decode("0a"), ""),
]
for name, got, exp in tests:
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"case": name, "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(tests)}))