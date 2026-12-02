import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
ascii_chars = ''.join(map(chr,range(128)))
bad = [c for c in ascii_chars if c.upper() not in 'IVXLCDM']
cases = [p+c+q for c in bad for p,q in [('',''),('I',''),('','v'),('M','x')]]
cases += [''.join(rng.choices(ascii_chars,k=rng.randrange(40)))+rng.choice(bad) for _ in range(200)]
for s in cases:
    try:
        got = 'returned ' + repr(m.from_roman(s))[:80]
    except KeyError:
        continue
    except Exception as e:
        got = type(e).__name__
    print(json.dumps({'verdict':'fail','witness':{'s':s,'got':got}}))
    break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))