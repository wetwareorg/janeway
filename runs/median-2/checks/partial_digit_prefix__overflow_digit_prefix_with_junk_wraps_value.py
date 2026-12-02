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

base = run_median("42abc\n")
if base.returncode != 0 or base.stdout.strip() != "42":
    print(json.dumps({"verdict": "fail", "witness": {"baseline": "42abc", "rc": base.returncode, "out": base.stdout.strip()}}))
    raise SystemExit(0)

cases = [
    ("99999999999999999999abc\n", 99999999999999999999),
    ("2147483648abc\n", 2147483648),
    ("-2147483649xyz\n", -2147483649),
]

for text, expected_val in cases:
    res = run_median(text)
    out = res.stdout.strip()
    if res.returncode != 0 or out != str(expected_val):
        print(json.dumps({
            "verdict": "fail",
            "witness": {
                "stdin": text.strip(),
                "expected_prefix_value": str(expected_val),
                "actual_stdout": out,
                "returncode": res.returncode,
            },
        }))
        raise SystemExit(0)

print(json.dumps({"verdict": "pass", "witness": {"tested": len(cases)}}))
