import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "roman.py")
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
alpha = "IVXLCDMivxlcdm"
rng = random.Random(0)
toks = ["I", "iv", "IV", "IIII", "MCMXCIV", "ic", "Mm"]
for _ in range(200):
    toks.append("".join(rng.choice(alpha) for _ in range(rng.randint(1, 12))))
for t in toks:
    if t.isdigit() or t == "":
        continue
    r = subprocess.run([sys.executable, script, t], capture_output=True, text=True)
    want = m.from_roman(t)
    if r.returncode != 0 or r.stdout.strip() != str(want):
        print(json.dumps({"verdict": "fail", "witness": {"t": t, "out": r.stdout, "want": want, "code": r.returncode}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(toks)}))
