import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
exp = "invalid literal for int() with base 10: ''"
chars = ["a", " ", "\n", "\t", "\x00", "-", "+", "½", "Ⅳ", "🐍"]
while len(chars) < 250:
    c = chr(rng.randint(0, 0x10FFFF))
    if not (0xD800 <= ord(c) <= 0xDFFF) and not c.isdigit():
        chars.append(c)
for c in chars:
    try:
        r = m.decode(c)
        print(json.dumps({"verdict": "fail", "witness": {"char": c, "returned": r}}))
        break
    except ValueError as e:
        if str(e) != exp:
            print(json.dumps({"verdict": "fail", "witness": {"char": c, "msg": str(e)}}))
            break
else:
    print(json.dumps({"verdict": "pass", "witness": len(chars)}))
