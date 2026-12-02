import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
cases = [(s,w) for s in ['', 'a','a bb c','猫 🙂 e\u0301','x'*100000+' a b','abcd e'] for w in [1,2,3,4,5,6,2**31-1,2**100]]
cases += [('\u2003'.join(''.join(rng.choices('abc猫🙂\u0301',k=rng.randrange(1,12))) for _ in range(rng.randrange(30))),rng.randrange(1,51)) for _ in range(250)]
for s,w in cases:
    words = s.split()
    offset = 0
    for i,line in enumerate(m.wrap(s,w)):
        prefixes = [' '.join(words[offset:j]) for j in range(offset+1,len(words)+1)]
        expected = max((p for p in prefixes if len(p)<=w),key=len,default=prefixes[0] if prefixes else None)
        if line != expected:
            print(json.dumps({'verdict':'fail','witness':[s[:100],len(s),w,i,line[:100],None if expected is None else expected[:100]]}))
            raise SystemExit
        offset += len(line.split())
print(json.dumps({'verdict':'pass','witness':len(cases)}))