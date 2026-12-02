import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("rle", script)
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
cases = [
    ("decode", "3a1b"),
    ("help", "3a1b"),
    ("", ""),
    ("--version", "2x"),
    ("decode", "3\r"),
    ("help", "1\r1\n"),
]
for mode, x1 in cases:
    p = subprocess.run([sys.executable, script, mode], input=x1.encode("utf-8"), capture_output=True)
    out = p.stdout.decode("utf-8", errors="replace")
    exp = rle.decode(x1)
    if p.returncode != 0 or out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"mode": mode, "x1": x1, "out": out, "exp": exp, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))