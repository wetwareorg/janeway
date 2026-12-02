import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
words = ["a", "Z", "\u00e9", "\u4e16\u754c", "x"*100, "-"*3]
widths = [1, 2, 70, 2**31-1]
n = 0
for i in range(200):
    words.append("".join(rng.choice("abcXYZ\u00e9\u4e16") for _ in range(rng.randint(1, 40))))
for word in words:
    for w in widths + [rng.randint(1, max(1, len(word)-1))]:
        n += 1
        got = m.wrap(word, w)
        if got != [word]:
            print(json.dumps({"verdict": "fail", "witness": {"word": word, "width": w, "got": got}}))
            raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
