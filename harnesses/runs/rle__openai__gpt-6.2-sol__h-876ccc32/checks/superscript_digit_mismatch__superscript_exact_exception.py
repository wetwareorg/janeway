import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = ['²'+c for c in 'a \n\x00\ud800½Ⅳ🙂-+']
cases += ['²-2147483648','²a'+'9'*10000]
while len(cases) < 262:
    c = chr(rng.randrange(0x110000))
    if not c.isdigit():
        cases.append('²'+c+''.join(rng.choices('a0²🙂\n',k=rng.randrange(40))))
want = ['ValueError', "invalid literal for int() with base 10: '²'"]
for s in cases:
    try:
        got = ['returned',repr(m.decode(s))[:100]]
    except Exception as e:
        got = [type(e).__name__,str(e)]
    if got != want:
        print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),got]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))