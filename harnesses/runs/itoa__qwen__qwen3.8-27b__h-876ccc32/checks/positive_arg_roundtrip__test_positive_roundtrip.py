import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "itoa", os.path.join(SRC, "itoa.c")], check=True)
tests = ["1", "42", "999", "123abc", "  7", "1000000"]
for arg in tests:
    r = subprocess.run(["./itoa", "10", arg], capture_output=True, text=True)
    # compute expected: atoi of arg in C
    # For simple cases we know atoi result
    expected_map = {"1": "1", "42": "42", "999": "999", "123abc": "123", "  7": "7", "1000000": "1000000"}
    expected = expected_map[arg] + "\n"
    if r.stdout != expected:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "got": repr(r.stdout), "expected": repr(expected)}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": tests}))