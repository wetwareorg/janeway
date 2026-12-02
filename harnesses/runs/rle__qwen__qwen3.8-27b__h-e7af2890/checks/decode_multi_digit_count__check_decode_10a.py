import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
results = {"10a": m.decode("10a"), "100a": m.decode("100a"), "999a": m.decode("999a")}
expected = {"10a": "a"*10, "100a": "a"*100, "999a": "a"*999}
for k in results:
    if results[k] != expected[k]:
        print(json.dumps({"verdict": "fail", "witness": {"input": k, "expected_len": len(expected[k]), "got_len": len(results[k])}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "all multi-digit counts decode correctly"}))
