import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)

def tdiv(a):
    q = abs(a) // 2
    return q if a >= 0 else -q

def expect(xs):
    ys = sorted(xs)
    n = len(ys)
    v = ys[n // 2] if n % 2 else tdiv(ys[n // 2 - 1] + ys[n // 2])
    return "%d\n" % v
tried = 0
for n in (1, 2, 17):
    base = [rng.randint(-1000000, 1000000) for _ in range(n)]
    for perm in (base, list(reversed(base))):
        tried += 1
        p = subprocess.run(["./prog"], input=" ".join(map(str, perm)).encode(), capture_output=True)
        if p.stdout.decode() != expect(base):
            print(json.dumps({"verdict":"fail","witness":perm}))
            raise SystemExit
for _ in range(200):
    xs = [rng.randint(-1000000, 1000000) for _ in range(rng.randint(1, 9))]
    rev = list(reversed(xs))
    tried += 1
    p = subprocess.run(["./prog"], input=" ".join(map(str, rev)).encode(), capture_output=True)
    if p.stdout.decode() != expect(xs):
        print(json.dumps({"verdict":"fail","witness":{"xs":xs,"rev":rev,"out":p.stdout.decode()}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":tried}))
