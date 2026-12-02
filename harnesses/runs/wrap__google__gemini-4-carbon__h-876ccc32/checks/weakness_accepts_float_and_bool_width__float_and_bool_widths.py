import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
samples = ["", "a", "ab cd", "abcde f", "abcd e", "abc de", "abcdef"]
for _ in range(250):
    samples.append(" ".join("x" * rng.randint(1, 7) for _ in range(rng.randint(0, 15))))
tried = 0
for s in samples:
    tried += 1
    if m.wrap(s, True) != m.wrap(s, 1) or m.wrap(s, 5.9) != m.wrap(s, 5):
        print(json.dumps({"verdict": "fail", "witness": {"text": s}})); raise SystemExit
    try:
        m.wrap(s, False)
        print(json.dumps({"verdict": "fail", "witness": {"text": s, "false_did_not_raise": True}})); raise SystemExit
    except ValueError as e:
        if str(e) != "width must be positive":
            print(json.dumps({"verdict": "fail", "witness": {"text": s, "msg": str(e)}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))