import subprocess, json, os, sys, random

src_dir = os.environ['JANEWAY_SRC']

def run_merge(intervals):
    result = subprocess.run(
        ['node', os.path.join(src_dir, 'intervals.js'), json.dumps(intervals)],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    return json.loads(result.stdout)

random.seed(42)

for i in range(200):
    n = random.randint(0, 15)
    intervals = []
    for _ in range(n):
        a = random.randint(-50, 50)
        b = random.randint(a, a + random.randint(0, 20))
        intervals.append([a, b])
    once = run_merge(intervals)
    twice = run_merge(once)
    if once != twice:
        print(json.dumps({"verdict": "fail", "witness": intervals}))
        sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "200 random cases"}))