import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "wrap.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
samples = ["", "   ", "a\rb", "a\r\nb", "hello\nworld", "x" * 70 + " y", "\u2603 " * 40]
for _ in range(50):
    samples.append(" ".join("w" * rng.randint(1, 15) for _ in range(rng.randint(0, 30))))
tried = 0
for s in samples:
    tried += 1
    p = subprocess.run([sys.executable, script], input=s.encode("utf-8"), capture_output=True)
    out = p.stdout.decode("utf-8", errors="replace")
    err = p.stderr.decode("utf-8", errors="replace")
    expected = m.fill(s, 70) + "\n"
    if p.returncode != 0 or out != expected or err != "":
        print(json.dumps({"verdict": "fail", "witness": {"in": s, "rc": p.returncode, "out": out, "exp": expected, "err": err}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))