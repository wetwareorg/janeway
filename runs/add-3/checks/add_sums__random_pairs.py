import json, os, random, sys
sys.path.insert(0, os.environ["JANEWAY_SRC"])
from add import add
rng = random.Random(os.environ["JANEWAY_SEED"])
for _ in range(200):
    a, b = rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6)
    if add(a, b) != a + b:
        print(json.dumps({"verdict": "fail", "witness": [a, b]}))
        sys.exit()
print(json.dumps({"verdict": "pass", "witness": "200 seeded pairs"}))
