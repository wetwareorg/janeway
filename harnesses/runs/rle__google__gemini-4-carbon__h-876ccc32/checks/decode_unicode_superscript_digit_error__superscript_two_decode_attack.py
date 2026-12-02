import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
if rle.encode("²") != "1²":
    print(json.dumps({"verdict": "fail", "witness": {"encode_sup2": rle.encode("²")}}))
    raise SystemExit(0)
chars = ["a", " ", "\0", "\n", "-", "½", "😀"]
while len(chars) < 220:
    ch = chr(rng.randint(0, 5000))
    if not ch.isdigit():
        chars.append(ch)
for x0 in chars:
    for prefix in ("²", "1²"):
        try:
            got = rle.decode(prefix + x0)
            print(json.dumps({"verdict": "fail", "witness": {"input": prefix + x0, "got": got}}))
            raise SystemExit(0)
        except ValueError:
            pass
print(json.dumps({"verdict": "pass", "witness": len(chars)}))