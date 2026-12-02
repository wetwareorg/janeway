import importlib.util, os, json, random
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
letters='IVXLCDM'
rng=random.Random(0)
samples=['','i','iv','IV','mcmxciv','McMxCiV','IiIi','xC','cM','d','l','v']
for i in range(200):
    raw=''.join(rng.choice(letters) for _ in range(rng.randint(0,12)))
    mixed=''.join(c.lower() if rng.random()<0.5 else c for c in raw)
    samples.append(mixed)
bad=None
for t in samples:
    try:
        a,b=m.from_roman(t),m.from_roman(t.upper())
    except Exception as e:
        bad={'s':t,'exc':type(e).__name__}; break
    if a!=b:
        bad={'s':t,'mixed':a,'upper':b}; break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad if bad else {'n':len(samples)}}))