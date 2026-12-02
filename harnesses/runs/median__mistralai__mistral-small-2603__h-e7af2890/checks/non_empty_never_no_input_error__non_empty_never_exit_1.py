import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)

test_inputs = ["1", "1 2", "-1 0 1", "1" * 1000]
for inp in test_inputs:
    result = subprocess.run(["./median"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode == 1:
        print(json.dumps({"verdict": "fail", "witness": inp}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(test_inputs)}))