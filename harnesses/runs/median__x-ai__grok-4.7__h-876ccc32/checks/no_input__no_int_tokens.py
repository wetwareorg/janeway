import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)

def nints(s):
    i, n = 0, 0
    while i < len(s):
        while i < len(s) and s[i] in " \t\n\r\v\f":
            i += 1
        if i >= len(s):
            break
        if s[i] in "+-":
            i += 1
        if i < len(s) and s[i].isdigit():
            while i < len(s) and s[i].isdigit():
                i += 1
            n += 1
        else:
            break
    return n

def run(s):
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    return p.returncode, p.stdout, p.stderr
rng = random.Random(0)
cands = ["", " ", "\n\t", "+", "-", "++", "abc", ".", "x1", "+"]
for _ in range(200):
    cands.append("".join(rng.choice("abc+- \t\n.xyz") for _ in range(rng.randint(0, 6))))
tried = 0
for s in cands:
    if nints(s) != 0:
        continue
    tried += 1
    rc, out, err = run(s)
    if rc != 1 or out != b"" or err != b"median: no input\n":
        print(json.dumps({"verdict":"fail","witness":s}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":tried}))
