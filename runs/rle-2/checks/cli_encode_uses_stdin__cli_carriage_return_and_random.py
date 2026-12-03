import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

rng = random.Random(0)
alpha = "abc012\n\r\t\u00e9"
samples = ["", "a", "aaab", "\r", "\r\n", "\r\r", "a\rb"]
for _ in range(50):
    samples.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 25))))

tried = 0
for s in samples:
    tried += 1
    proc = subprocess.run([sys.executable, script, "encode"], input=s.encode("utf-8"), capture_output=True)
    if proc.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "rc": proc.returncode}}))
        raise SystemExit(0)
    out = proc.stdout.decode("utf-8")
    exp = m.encode(s)
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "cli_stdout": out, "encode": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
