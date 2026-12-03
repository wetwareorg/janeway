import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

enc = m.encode("111")
dec = m.decode("31")
if not (enc == "31" and dec == "111"):
    print(json.dumps({"verdict": "fail", "witness": {"encode_111": enc, "decode_31": dec}}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": {"encode_111": enc, "decode_31": dec}}))
