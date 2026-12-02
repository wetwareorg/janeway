import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
for width in [1, 2, 3, 5, 10, 20, 70]:
    for _ in range(200):
        n = rng.randint(0, 15)
        words = ["a" * rng.randint(1, width) for _ in range(n)]
        text = " ".join(words)
        result = m.wrap(text, width)
        for line in result:
            if len(line) > width:
                print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": width, "line": line}}))
                sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "1400 random cases + boundary widths"}))
