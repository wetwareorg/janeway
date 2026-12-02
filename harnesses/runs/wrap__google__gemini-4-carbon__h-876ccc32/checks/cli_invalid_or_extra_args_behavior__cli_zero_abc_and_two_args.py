import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "wrap.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
samples = ["", "hello world test wrapping", "a\rb\r\nc", "\u0085\u2028word"] + [" ".join("k" * rng.randint(1, 12) for _ in range(10)) for _ in range(30)]
tried = 0
for s in samples:
    tried += 1
    b = s.encode("utf-8")
    p0 = subprocess.run([sys.executable, script, "0"], input=b, capture_output=True)
    pa = subprocess.run([sys.executable, script, "abc"], input=b, capture_output=True)
    p2 = subprocess.run([sys.executable, script, "10", "ignored"], input=b, capture_output=True)
    e0 = p0.stderr.decode("utf-8", errors="replace")
    ea = pa.stderr.decode("utf-8", errors="replace")
    o2 = p2.stdout.decode("utf-8", errors="replace")
    if p0.returncode == 0 or "ValueError: width must be positive" not in e0:
        print(json.dumps({"verdict": "fail", "witness": {"case": "0", "rc": p0.returncode, "err": e0}})); raise SystemExit
    if pa.returncode == 0 or "ValueError" not in ea:
        print(json.dumps({"verdict": "fail", "witness": {"case": "abc", "rc": pa.returncode, "err": ea}})); raise SystemExit
    if p2.returncode != 0 or o2 != m.fill(s, 10) + "\n":
        print(json.dumps({"verdict": "fail", "witness": {"case": "10_ignored", "in": s, "rc": p2.returncode, "out": o2}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))