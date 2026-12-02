import json, os, random, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
units = ('','I','II','III','IV','V','VI','VII','VIII','IX')
tens = ('','X','XX','XXX','XL','L','LX','LXX','LXXX','XC')
hundreds = ('','C','CC','CCC','CD','D','DC','DCC','DCCC','CM')
rng = random.Random(0)
cases = [1, 3999] + [rng.randint(1,3999) for _ in range(200)] + list(range(1,4000))
for n in cases:
    want = 'M'*(n//1000) + hundreds[n//100%10] + tens[n//10%10] + units[n%10]
    try:
        got = m.to_roman(n)
    except Exception as e:
        got = type(e).__name__
    if got != want:
        print(json.dumps({'verdict':'fail','witness':{'n':n,'got':repr(got)[:100],'want':want}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))