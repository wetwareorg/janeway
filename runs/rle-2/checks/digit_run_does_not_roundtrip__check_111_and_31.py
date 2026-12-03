import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

e = m.encode("111")
d = m.decode("31")
if e != "31" or d != "":
    print(json.dumps({"verdict": "fail", "witness": {"encode_111": e, "decode_31": d}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"encode_111": e, "decode_31": d}}))
