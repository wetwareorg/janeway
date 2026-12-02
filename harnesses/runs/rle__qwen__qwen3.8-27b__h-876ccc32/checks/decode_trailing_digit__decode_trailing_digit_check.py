import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
test_cases = ["3a1", "3a12", "1a2b3", "10a5", "1", "12", "3a1b2c3", "2x99"]
for s in test_cases:
    assert s[-1].isdigit(), f"{s} does not end with digit"
    stripped = s.rstrip("0123456789")
    try:
        r1 = m.decode(s)
    except ValueError:
        r1 = "__error__"
    try:
        r2 = m.decode(stripped)
    except ValueError:
        r2 = "__error__"
    if r1 != r2:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "stripped": stripped, "decode_input": r1, "decode_stripped": r2}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(test_cases)} trailing-digit strings tested"}))
