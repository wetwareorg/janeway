import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [chr(i) for i in range(128) if not chr(i).isdigit()] + ["\u2155", "\U0001f600"]
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if not (0xD800 <= cp <= 0xDFFF) and not chr(cp).isdigit():
        cases.append(chr(cp))
for c in cases:
    try:
        got = m.decode("0" + c)
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"c": c, "error": repr(exc)}})); raise SystemExit
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"c": c, "got": got}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
