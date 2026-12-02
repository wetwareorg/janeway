import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alphabet = "abc123"
for trial in range(200):
    n = rng.randint(1, 8)
    s = ""
    for _ in range(n):
        c = rng.choice(alphabet)
        if s and c == s[-1]:
            c = rng.choice([x for x in alphabet if x != s[-1]])
        s += c
    if m.decode(m.encode(s)) != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": m.encode(s), "decoded": m.decode(m.encode(s))}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "200 random inputs tried"}))
