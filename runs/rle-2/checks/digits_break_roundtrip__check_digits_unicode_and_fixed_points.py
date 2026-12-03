import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
unicode_digits = [c for c in (chr(i) for i in range(0x10000)) if c.isdigit() and c not in "0123456789"][:20]
cases = ["0", "1", "1a", "a1", "22", "11a"] + [c for c in unicode_digits] + [c + "a" for c in unicode_digits]
alphabet = "0123ab" + "".join(unicode_digits[:3])
for _ in range(300):
    s = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 8)))
    if any(c.isdigit() for c in s):
        cases.append(s)
for x in cases:
    if not any(c.isdigit() for c in x):
        continue
    try:
        got = m.decode(m.encode(x))
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "error": repr(exc)}})); raise SystemExit
    if got == x:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "encoded": m.encode(x), "decoded": got}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
