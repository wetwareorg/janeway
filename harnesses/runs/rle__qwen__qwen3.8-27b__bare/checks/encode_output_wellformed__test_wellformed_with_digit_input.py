import importlib, os, json, re
spec = importlib.util.spec_from_file_location("rle", os.path.join(os.environ["JANEWAY_SRC"], "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
# Well-formed RLE: one or more digits followed by exactly one non-digit, repeated
pattern = re.compile(r'^(\d+\D)+$')
test_inputs = ["1", "2", "12", "a1b", "99"]
failures = []
for s in test_inputs:
    encoded = rle.encode(s)
    if not pattern.match(encoded):
        failures.append((s, encoded))
if failures:
    print(json.dumps({"verdict": "fail", "witness": f"encode({failures[0][0]!r}) = {failures[0][1]!r} is not well-formed RLE"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "all tested inputs produced well-formed RLE"}))