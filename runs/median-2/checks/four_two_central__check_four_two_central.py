import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
def tdiv2(s):
    return -(abs(s) // 2) if s < 0 else s // 2
quads = [
    (-1000000, -4, -1, 1000000), (1000000, 2, 1, -1000000),
    (0, 0, 0, 1000000), (-1000000, 0, 0, 0), (-5, -3, -2, -1)
] + [tuple(rng.randint(-1000000, 1000000) for _ in range(4)) for _ in range(220)]
for q in quads:
    s = sorted(q)
    exp = f"{tdiv2(s[1] + s[2])}\n"
    p = subprocess.run(["./prog"], input=" ".join(map(str, q)).encode(), capture_output=True)
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"quad": list(q), "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(quads)}))
