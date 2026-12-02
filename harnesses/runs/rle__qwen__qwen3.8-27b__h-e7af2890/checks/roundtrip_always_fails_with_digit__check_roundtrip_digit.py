import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tests = ["1", "a1", "1a", "123", "a1b", "1a1", "a"*5+"1"+"b"*5, "9"*10, "a"*3+"5"*3+"b"*3, "0", "00", "10", "a10b"]
for i in range(100):
    r = random.Random(i)
    tests.append("".join(r.choice("abc123") for _ in range(r.randint(1,30))))
for s in tests:
    if not s or not any(c.isdigit() for c in s):
        continue
    if m.decode(m.encode(s)) == s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": m.encode(s), "decoded": m.decode(m.encode(s))}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} digit-containing strings all fail round-trip"}))
