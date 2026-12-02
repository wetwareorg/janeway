import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
tests = ["a", "abc", "a"*10, "a"*100, "a"*1000, "ab"*50, "xyzxyz", "héllo wörld", "a"*999 + "b"*999]
for i in range(50):
    r = random.Random(i)
    tests.append("".join(r.choice("abcxyz") for _ in range(r.randint(1,200))))
for s in tests:
    if any(c.isdigit() for c in s):
        continue
    if m.decode(m.encode(s)) != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s[:50], "encoded": m.encode(s)[:50], "decoded": m.decode(m.encode(s))[:50]}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} digit-free strings tested"}))
