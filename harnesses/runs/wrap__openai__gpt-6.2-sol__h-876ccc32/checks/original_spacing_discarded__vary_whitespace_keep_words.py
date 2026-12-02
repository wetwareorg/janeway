import importlib.util, json, os, random
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'wrap.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
ws = [' ', '\r\n\r\n','\t','\x1c','\u0085','\u2028','\u2029','\u2003']
cases = [(a,w) for a in [[],['a'],['a','b'],['猫','e\u0301','🙂'],['x'*100000,'y']] for w in [1,3,70,2**31-1,2**100]]
cases += [([rng.choice(['猫','a','🙂','xyz'])*rng.randrange(1,8) for _ in range(rng.randrange(35))],rng.randrange(1,71)) for _ in range(250)]
for words,w in cases:
    a = ' '.join(words)
    b = '\u2003'+''.join(word+rng.choice(ws)*rng.randrange(1,6) for word in words)+'\n\n'
    expected = []
    i = 0
    while i < len(words):
        j = max((j for j in range(i+1,len(words)+1) if sum(map(len,words[i:j]))+j-i-1<=w),default=i+1)
        expected.append(' '.join(words[i:j]))
        i = j
    x,y = m.wrap(a,w),m.wrap(b,w)
    if x != y:
        print(json.dumps({'verdict':'fail','witness':[a[:80],b[:80],w,repr(x)[:80],repr(y)[:80],repr(expected)[:80]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))