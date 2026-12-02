import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
texts = ["", "a", "hello world", "\u00a0", "\u2028", "x"*50]
widths = [0, -1, -2**31, 1-2**31, -10**9]
n = 0
for i in range(200):
    texts.append("".join(rng.choice("ab \n\t\u00e9") for _ in range(rng.randint(0, 12))))
    widths.append(rng.randint(-100000, 0))
for t in texts:
    for w in widths:
        n += 1
        try:
            m.wrap(t, w)
        except ValueError as e:
            if str(e) != "width must be positive":
                print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "msg": str(e)}}))
                raise SystemExit
            continue
        except Exception as e:
            print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "exc": type(e).__name__}}))
            raise SystemExit
        print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
