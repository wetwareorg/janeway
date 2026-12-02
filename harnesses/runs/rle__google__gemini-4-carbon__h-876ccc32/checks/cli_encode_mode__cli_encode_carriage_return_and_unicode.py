import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("rle", script)
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
cases = ["", "aaab", "\r", "\r\n", "a\rb", "\0\0", "😀😀"]
for _ in range(30):
    cases.append("".join(rng.choice(["a", "b", "\n", "\r", "0"]) for _ in range(rng.randint(0, 15))))
for x0 in cases:
    p = subprocess.run([sys.executable, script, "encode"], input=x0.encode("utf-8"), capture_output=True)
    out = p.stdout.decode("utf-8", errors="replace")
    err = p.stderr.decode("utf-8", errors="replace")
    exp = rle.encode(x0)
    if p.returncode != 0 or err != "" or out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "out": out, "exp": exp, "rc": p.returncode, "err": err}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))