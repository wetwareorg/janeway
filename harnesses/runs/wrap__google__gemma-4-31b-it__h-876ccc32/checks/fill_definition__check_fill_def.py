import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

rng = random.Random(0)
for _ in range(200):
    text = " ".join(["" + chr(random.randint(33, 126)) * rng.randint(1, 20) for _ in range(rng.randint(0, 10))])
    width = rng.randint(1, 50)
    if m.fill(text, width) != "\n".join(m.wrap(text, width)):
        print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": width}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 200}))