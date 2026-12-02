import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
rng = random.Random(0)
words = ["a", "hello", "x"*80, "x"*71, "\u00e9", "-"*100]
for i in range(200):
    words.append("".join(rng.choice("abcXYZ") for _ in range(rng.randint(1, 90))))
n = 0
for word in words:
    n += 1
    p = subprocess.run([sys.executable, os.path.join(SRC, "wrap.py")], input=word, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != word + "\n":
        print(json.dumps({"verdict": "fail", "witness": {"word": word, "stdout": p.stdout, "code": p.returncode, "err": p.stderr}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
