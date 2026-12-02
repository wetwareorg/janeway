import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
test_strings = ["a", "abc", "hello", "\n", "\t", "\u00e9", "x y z"]
for s in test_strings:
    assert not any(c.isdigit() for c in s), f"{s} has a digit"
    try:
        m.decode(s)
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": "no exception raised"}}))
        break
    except ValueError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": f"wrong exception: {type(e).__name__}"}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(test_strings)} non-digit strings all raised ValueError"}))
