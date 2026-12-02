import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
digits = [chr(i) for i in range(0x110000) if chr(i).isdigit()]
cases = ['0','²','٣','①','2147483647','2147483648','²٣'*10000,'0'*100000]
cases += digits
cases += [''.join(rng.choices(digits,k=rng.randrange(1,100))) for _ in range(250)]
for s in cases:
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        got = repr(e)
    if got != '':
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),repr(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))