import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
script = os.path.join(SRC, "rle.py")

candidates = ["", "1a", "3a1b", "1\r", "a", "2ab", "1é"]
rng = random.Random(0)
for _ in range(50):
    candidates.append("".join(f"{rng.randint(1,5)}{rng.choice('abc\n\r')}" for _ in range(rng.randint(0, 4))))

for s in candidates:
    for mode in ["encode", "decode", "other"]:
        proc = subprocess.run([sys.executable, script, mode], input=s.encode("utf-8"), capture_output=True)
        try:
            exp = m.encode(s) if mode == "encode" else m.decode(s)
        except Exception as e:
            exp = None
        if proc.returncode != 0 or exp is None or proc.stdout.decode("utf-8") != exp:
            print(json.dumps({"verdict": "fail", "witness": {"mode": mode, "input": s, "rc": proc.returncode, "stdout": proc.stdout.decode("utf-8", "replace"), "expected": exp}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
