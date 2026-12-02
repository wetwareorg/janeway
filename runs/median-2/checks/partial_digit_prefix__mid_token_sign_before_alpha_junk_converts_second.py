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

b1 = run_median("10abc\n")
b2 = run_median("10 20\n")
if b1.returncode != 0 or b1.stdout.strip() != "10" or b2.returncode != 0 or b2.stdout.strip() != "15":
    print(json.dumps({"verdict": "fail", "witness": {"b1": b1.stdout.strip(), "b2": b2.stdout.strip(), "rc1": b1.returncode, "rc2": b2.returncode}}))
    raise SystemExit(0)

cases = [
    ("10+90abc\n", "10"),
    ("100-90xyz\n", "100"),
    ("0+50foo\n", "0"),
]

for text, expected_single in cases:
    res = run_median(text)
    out = res.stdout.strip()
    if res.returncode != 0 or out != expected_single:
        print(json.dumps({
            "verdict": "fail",
            "witness": {
                "stdin": text.strip(),
                "expected_if_next_conversion_failed": expected_single,
                "actual_stdout": out,
                "returncode": res.returncode,
            },
        }))
        raise SystemExit(0)

print(json.dumps({"verdict": "pass", "witness": {"tested": len(cases)}}))
