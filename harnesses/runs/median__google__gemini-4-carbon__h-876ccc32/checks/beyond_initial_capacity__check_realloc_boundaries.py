import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
count = 0
for x0 in range(17, 200, 2):
    arr = list(range(1, x0 + 1))
    for variant in [arr, rng.sample(arr, len(arr))]:
        p = subprocess.run(["./prog"], input=" ".join(map(str, variant)).encode(), capture_output=True)
        count += 1
        if p.stdout != f"{(x0 + 1) // 2}\n".encode() or p.returncode != 0:
            print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "got": p.stdout.decode("utf-8", "replace")}}))
            raise SystemExit(0)
for _ in range(50):
    x0 = rng.randrange(201, 2001, 2)
    arr = list(range(1, x0 + 1))
    rng.shuffle(arr)
    p = subprocess.run(["./prog"], input=" ".join(map(str, arr)).encode(), capture_output=True)
    count += 1
    if p.stdout != f"{(x0 + 1) // 2}\n".encode() or p.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "got": p.stdout.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": count}))