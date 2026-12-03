import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
cases = [("-4 -1\n", "-2\n"), ("1 2 foo\n", "1\n"), ("1.9 2.8\n", "1\n")]
for s, want in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    got = p.stdout.decode("utf-8", "replace")
    if got != want:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "expected": want, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
