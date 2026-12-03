import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
rle_py = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", rle_py)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = ["", "3a1b", "1\n2 ", "2🐍", "42"]
for _ in range(30):
    raw = "".join(rng.choice("abc \n🐍") for _ in range(rng.randint(0, 15)))
    cases.append(m.encode(raw))
for x0 in cases:
    p1 = subprocess.run([sys.executable, rle_py, "encode"], input=x0, text=True, capture_output=True)
    p2 = subprocess.run([sys.executable, rle_py, "xyz"], input=x0, text=True, capture_output=True)
    if p1.returncode != 0 or p1.stdout != m.encode(x0) or p2.returncode != 0 or p2.stdout != m.decode(x0):
        print(json.dumps({"verdict": "fail", "witness": {"input": x0, "p1": p1.stdout, "p2": p2.stdout}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
