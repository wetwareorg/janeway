import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

samples = ["\r", "\r\n", "a\rb", "", "aaab", "\n", "\u2603", "11"]
rng = random.Random(0)
for _ in range(40):
    samples.append("".join(rng.choice(["a", "b", "\n", "\r", "1", "\u00e9"]) for _ in range(rng.randint(0, 12))))

for s in samples:
    res = subprocess.run([sys.executable, script, "encode"], input=s.encode("utf-8"), capture_output=True)
    if res.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "rc": res.returncode, "err": res.stderr.decode("utf-8", "replace")[-120:]}}))
        raise SystemExit(0)
    got = res.stdout.decode("utf-8")
    exp = m.encode(s)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "stdout": got, "encode": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
