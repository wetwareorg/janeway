import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
test_chars = ["a", "z", "1", "9", " ", "\n", "\t", "\u00e9", "\u4e2d", "\x00"]
for c in test_chars:
    expected = "1" + c
    got = m.encode(c)
    if got != expected:
        print(json.dumps({"verdict": "fail", "witness": {"input": repr(c), "expected": repr(expected), "got": repr(got)}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(test_chars)} single chars tested"}))
