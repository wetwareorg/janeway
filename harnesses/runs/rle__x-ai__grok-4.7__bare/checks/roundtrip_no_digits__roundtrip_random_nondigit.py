import importlib.util, os, json, random
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
alpha=''.join(chr(c) for c in range(32,127) if not chr(c).isdigit())+'\n\t\u00e9\u03b1\u2603'
rng=random.Random(0)
cases=['', 'a'*5000, 'ab'*200, alpha, ' '*50]
for n in range(80):
    cases.append(''.join(rng.choice(alpha) for _ in range(rng.randint(0,40))))
wit=None
for x in cases:
    if any(ch.isdigit() for ch in x): continue
    y=m.decode(m.encode(x))
    if y!=x:
        wit={'x':x[:80],'enc':m.encode(x)[:80],'dec':y[:80]}; break
print(json.dumps({'verdict':'fail' if wit else 'pass','witness':wit or {'n':len(cases)}}))