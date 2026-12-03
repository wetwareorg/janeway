import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
xs = [1, 2, 9, 10, 999999, 1000000] + [rng.randint(1, 1000000) for _ in range(220)]
for x in xs:
    p = subprocess.run(["./prog"], input=f"+{x}".encode(), capture_output=True)
    exp = f"{x}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs)}))
