import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
enc, dec = m.encode("a" * 10), m.decode("10a")
if enc != "10a" or dec != "a" * 10:
    print(json.dumps({"verdict": "fail", "witness": {"enc": enc, "dec": dec}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"enc": enc, "dec_len": len(dec)}}))
