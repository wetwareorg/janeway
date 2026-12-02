import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
e = m.encode("a1")
d = m.decode("1a11")
if e != "1a11" or d != "a":
    print(json.dumps({"verdict": "fail", "witness": {"encode_a1": e, "decode_1a11": d}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "encode('a1')='1a11', decode('1a11')='a'"}))
