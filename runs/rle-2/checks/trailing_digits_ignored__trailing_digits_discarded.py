import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
p = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
digits = "0123456789²³①٢"
xs = ["", "0a", "1a", "2a3", "0", "99", "٢a", "3a1b2"]
for _ in range(220):
    xs.append("".join(f"{rng.randint(0, 6)}{rng.choice('abc😀\n')}" for _ in range(rng.randint(0, 4))) + rng.choice(["", "7", "٢"]))
for x0 in xs:
    x1 = rng.choice(["", "0", "²³①", str(2**31 - 1), "".join(rng.choice(digits) for _ in range(5))])
    if m.decode(x0 + x1) != m.decode(x0):
        print(json.dumps({"verdict": "fail", "witness": [x0, x1]})); sys.exit(0)
r1 = subprocess.run([sys.executable, p, "decode"], input="2a", text=True, capture_output=True, check=True)
r2 = subprocess.run([sys.executable, p, "decode"], input="2a²3", text=True, capture_output=True, check=True)
if r1.stdout != r2.stdout:
    print(json.dumps({"verdict": "fail", "witness": [r1.stdout, r2.stdout]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs) + 1}))
