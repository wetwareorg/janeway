import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
chars = ["a", " ", "\n", "\x00", "_", "Ω", "🐍"]
while len(chars) < 250:
    c = chr(rng.randint(0, 0x10FFFF))
    if not (0xD800 <= ord(c) <= 0xDFFF) and not c.isdigit():
        chars.append(c)
for c in chars:
    res = m.encode(c)
    if res != "1" + c:
        print(json.dumps({"verdict": "fail", "witness": {"char": c, "got": res}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(chars)}))
