import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
texts = ["", "a", "aaab", "\r", "\r\n", "a\rb", "\n\n", "\u00e9\U0001f600", "123"]
for _ in range(30):
    texts.append("".join(rng.choice(["a", "b", "1", "\n", "\r", " "]) for _ in range(rng.randint(0, 12))))
argvs = [["encode"], ["encode", "extra"]]
tried = 0
for argv in argvs:
    for t in texts:
        tried += 1
        p = subprocess.run([sys.executable, script] + argv, input=t.encode("utf-8"), capture_output=True)
        out = p.stdout.decode("utf-8", errors="replace")
        exp = m.encode(t)
        if p.returncode != 0 or out != exp:
            print(json.dumps({"verdict": "fail", "witness": {"argv": argv, "text": t, "rc": p.returncode, "out": out, "exp": exp}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))
