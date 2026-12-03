import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
chars = ["a", "Z", " ", "\x00", "\n", "-", "+", "_", "Ⅳ", "½", "😀", "\uffff"]
while len(chars) < 232:
    cp = rng.randint(0, 0x10FFFF)
    if not (0xD800 <= cp <= 0xDFFF) and not chr(cp).isdigit():
        chars.append(chr(cp))
for ch in chars:
    if m.encode(ch) != "1" + ch or m.decode("0" + ch) != "" or m.decode("01" + ch) != ch:
        print(json.dumps({"verdict": "fail", "witness": ch})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(chars)}))
