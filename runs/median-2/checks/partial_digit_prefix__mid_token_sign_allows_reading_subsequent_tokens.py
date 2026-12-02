import json
import os
import subprocess
import tempfile

src_dir = os.environ["JANEWAY_SRC"]
c_file = os.path.join(src_dir, "median.c")
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

work = tempfile.mkdtemp(dir=".")
bin_path = os.path.join(work, "median")
subprocess.run(["gcc", "-std=c17", "-O0", "-g", c_file, "-o", bin_path], check=True)

def run_median(stdin_text):
    return subprocess.run([bin_path], input=stdin_text, text=True, capture_output=True, timeout=5)

base = run_median("42abc 500 500 500\n")
if base.returncode != 0 or base.stdout.strip() != "42":
    print(json.dumps({"verdict": "fail", "witness": {"baseline": "42abc 500 500 500", "rc": base.returncode, "out": base.stdout.strip()}}))
    raise SystemExit(0)

cases = [
    ("10-20 500 500 500\n", "10"),
    ("10+20 500 500 500\n", "10"),
    ("2024-01-01 500 500 500\n", "2024"),
    ("1+0 999 999 999\n", "1"),
]

for text, expected_if_stopped in cases:
    res = run_median(text)
    out = res.stdout.strip()
    if res.returncode != 0 or out != expected_if_stopped:
        print(json.dumps({
            "verdict": "fail",
            "witness": {
                "stdin": text.strip(),
                "expected_if_stopped_at_junk": expected_if_stopped,
                "actual_stdout": out,
                "returncode": res.returncode,
            },
        }))
        raise SystemExit(0)

print(json.dumps({"verdict": "pass", "witness": {"tested": len(cases)}}))
