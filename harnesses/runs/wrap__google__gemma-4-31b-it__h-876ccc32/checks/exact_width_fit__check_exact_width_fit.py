import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

try:
    res = m.wrap("", 0)
    if len(res) > 1:
        print(json.dumps({"verdict": "fail", "witness": "len > 1"}))
        sys.exit(0)
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": str(e)}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "no_crash"}))