import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
test_cases = ["", " ", "\n", "\t", "  \n \t ", "a", "a b", "x" * 100]
for _ in range(200):
    n = rng.randint(0, 5)
    words = ["w" * rng.randint(1, 10) for _ in range(n)]
    sep = rng.choice([" ", "  ", "\n", "\t", " \n "])
    test_cases.append(sep.join(words))
for text in test_cases:
    result = m.wrap(text, 10)
    has_tokens = len(text.split()) > 0
    is_empty = len(result) == 0
    if has_tokens != (not is_empty):
        print(json.dumps({"verdict": "fail", "witness": {"text": repr(text), "result": result}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"{len(test_cases)} cases"}))
