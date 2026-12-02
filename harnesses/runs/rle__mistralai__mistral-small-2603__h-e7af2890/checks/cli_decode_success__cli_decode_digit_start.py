import json, os, subprocess, sys

SRC = os.environ["JANEWAY_SRC"]

result = subprocess.run(
    ["python3", os.path.join(SRC, "rle.py"), "decode"],
    input="1",
    capture_output=True,
    text=True
)

if result.returncode != 0 or result.stdout != "1" or result.stderr != "":
    print(json.dumps({
        "verdict": "fail",
        "witness": {
            "input": "1",
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    }))
    sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "tested digit input"}))