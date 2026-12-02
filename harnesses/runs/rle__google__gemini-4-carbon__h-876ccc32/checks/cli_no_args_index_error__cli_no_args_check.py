import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("rle", script)
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
cases = ["", "aaab", "3a1b", "\0", "\r\n", "😀" * 50]
for _ in range(25):
    cases.append("".join(rng.choice("abc123\n") for _ in range(rng.randint(0, 30))))
for x0 in cases:
    p = subprocess.run([sys.executable, script], input=x0.encode("utf-8"), capture_output=True)
    err = p.stderr.decode("utf-8", errors="replace")
    if p.returncode != 1 or "IndexError" not in err:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0[:20], "rc": p.returncode, "err": err[-120:]}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))