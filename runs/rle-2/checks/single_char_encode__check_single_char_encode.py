import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [chr(i) for i in range(128)] + ["\u00b2", "\u2155", "\U0001f600", "\U0010ffff"]
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if not (0xD800 <= cp <= 0xDFFF):
        cases.append(chr(cp))
for x in cases:
    try:
        got = m.encode(x)
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "error": repr(exc)}})); raise SystemExit
    if got != "1" + x:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
