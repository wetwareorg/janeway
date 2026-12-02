import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
chars = [chr(i) for i in range(32, 127)] + ["é", "ñ", "日", "\t", "\n", "\x00"]
for c in chars:
    expected = "1" + c
    got = m.encode(c)
    if got != expected:
        print(json.dumps({"verdict": "fail", "witness": {"char": repr(c), "expected": repr(expected), "got": repr(got)}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(chars)} single chars tested"}))
