import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("wrap", os.path.join(SRC, "wrap.py"))
wrap = importlib.util.module_from_spec(spec); spec.loader.exec_module(wrap)

# Try width=1 with various texts
for text in ["", "a", "ab", " ", "\n", "a\n", "a b"]:
    result = wrap.wrap(text, 1)
    if result:
        last_len = len(result[-1])
        if last_len < 1:
            print(json.dumps({"verdict": "fail", "witness": {"width": 1, "text": text, "last_line_length": last_len}}))
            sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "checked 6 inputs for width=1"}))