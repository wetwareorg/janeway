import importlib, os, json
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
test_strings = ["a", "abc", "aaa", "hello", "aabbcc", "x" * 15, "!@#$%", " ", "\n", "a" * 100]
failures = []
for s in test_strings:
    if any(c.isdigit() for c in s):
        continue
    encoded = rle.encode(s)
    decoded = rle.decode(encoded)
    if decoded != s:
        failures.append((s, encoded, decoded))
if failures:
    print(json.dumps({"verdict": "fail", "witness": failures[0]}))
else:
    print(json.dumps({"verdict": "pass", "witness": f"tested {len(test_strings)} strings"}))