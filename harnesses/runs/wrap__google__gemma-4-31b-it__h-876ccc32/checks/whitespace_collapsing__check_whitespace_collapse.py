import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

if m.fill("a  b", 10) != "a b" or m.fill("a\nb", 10) != "a b":
    print(json.dumps({"verdict": "fail", "witness": "whitespace_collapsing"}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "checked_examples"}))