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

# Test cases covering edge cases
test_cases = [
    [],
    [[1, 3]],
    [[1, 3], [2, 6], [8, 10]],
    [[1, 3], [3, 5]],       # touching (not merged due to strict <)
    [[1, 3], [3, 5], [5, 7]],
    [[5, 1], [3, 2]],       # reversed order
    [[-5, -1], [-3, 2]],    # negative numbers
    [[0, 0], [0, 0]],       # duplicate zero-length
    [[1, 5], [1, 3]],       # same start
    [[2, 5], [1, 3], [1, 4]],
    [[1, 1], [1, 2]],       # touching at single point
    [[1, 10], [2, 3], [4, 5], [6, 7]],  # nested
    [[10, 20], [1, 5], [3, 7]],
]

for tc in test_cases:
    once = run_merge(tc)
    twice = run_merge(once)
    if once != twice:
        print(json.dumps({"verdict": "fail", "witness": tc}))
        sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": test_cases[:3]}))