import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = ["", "a", "aaab", "a\r\nb", "a\rb", "\r", "\n", "x" * 50]
for n in range(15):
    cases.append("".join(chr(rng.randint(1, 126)) for _ in range(rng.randint(0, 20))))
for s in cases:
    p = subprocess.run([sys.executable, path, "encode"], input=s.encode("latin1"), capture_output=True)
    got = p.stdout.decode("latin1")
    if p.returncode != 0 or got != m.encode(s):
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "want": m.encode(s), "code": p.returncode}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": len(cases)}}))
