import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

_ = m.encode("a")
rng = random.Random(0)
starts = ["a", " ", "\t", "\n", "+", "-", "\x00", "\u00bd", "\u2163"]
samples = ["a", " 1a", "+1a", "-1a", "\n2b", "\u00bda"]
for _ in range(250):
    first = rng.choice(starts)
    rest = "".join(rng.choice("012abc \n") for _ in range(rng.randint(0, 10)))
    samples.append(first + rest)

for s in samples:
    assert s != "" and not s[0].isdigit()
    try:
        got = m.decode(s)
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "returned": got}}))
        raise SystemExit(0)
    except ValueError:
        pass
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "wrong_exc": repr(e)}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
