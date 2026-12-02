import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

# Search all BMP characters whose upper() consists solely of IVXLCDM
cands = []
for cp in range(0x110000):
    ch = chr(cp)
    u = ch.upper()
    if u and set(u).issubset(set('IVXLCDM')):
        cands.append(ch)

for c1 in cands:
    for c2 in cands:
        s = c1 + c2
        try:
            v1 = roman.from_roman(s)
            v2 = roman.from_roman(s.lower())
            v3 = roman.from_roman(s.upper())
            if not (v1 == v2 == v3):
                print(json.dumps({'verdict': 'fail', 'witness': {'s': s, 'vals': [v1, v2, v3]}}))
                sys.exit(0)
        except Exception as e:
            if set(s).issubset(set('ivxlcdmIVXLCDM')):
                print(json.dumps({'verdict': 'fail', 'witness': {'s': s, 'err': str(e)}}))
                sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cands': cands}}))
