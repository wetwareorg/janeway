import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
result = subprocess.run([sys.executable, os.path.join(SRC, "roman.py"), "4000"], capture_output=True, text=True)
has_exact_msg = "roman numerals cover 1..3999" in result.stderr and "Traceback" not in result.stderr
has_only_msg = result.stderr.strip() == "ValueError: roman numerals cover 1..3999"
print(json.dumps({"verdict": "fail" if not (has_exact_msg and has_only_msg) else "pass", "witness": result.stderr}))