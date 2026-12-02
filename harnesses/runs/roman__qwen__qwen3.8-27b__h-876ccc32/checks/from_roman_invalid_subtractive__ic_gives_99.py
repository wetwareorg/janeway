import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
v = m.from_roman("IC")
canon = m.to_roman(99)
if v != 99 or canon != "XCIX":
    print(json.dumps({"verdict": "fail", "witness": {"from_IC": v, "to_roman_99": canon}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "from_roman('IC')==99, to_roman(99)=='XCIX'"}))