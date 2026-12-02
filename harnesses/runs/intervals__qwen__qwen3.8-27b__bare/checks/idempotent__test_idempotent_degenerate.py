import subprocess, json, os, sys

src_dir = os.environ['JANEWAY_SRC']

def run_merge(intervals):
    result = subprocess.run(
        ['node', os.path.join(src_dir, 'intervals.js'), json.dumps(intervals)],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr)
    return json.loads(result.stdout)

# Degenerate cases
test_cases = [
    [[5, 5]] * 10,           # many identical zero-length
    [[-1000000, 1000000]],  # very wide
    [[-10**9, 10**9], [0, 0]],  # huge range with point
    [[1, 2], [2, 3], [3, 4], [4, 5]],  # chain of touching
    [[1, 1], [2, 2], [3, 3]],  # disjoint zero-length
    [[-1, 0], [0, 1], [1, 2]],  # touching at boundaries
]

for tc in test_cases:
    once = run_merge(tc)
    twice = run_merge(once)
    if once != twice:
        print(json.dumps({"verdict": "fail", "witness": tc}))
        sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": test_cases[:2]}))