import importlib.util, json, os, random, sys
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'rle.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
limit = getattr(sys, 'get_int_max_str_digits', lambda: 0)() or 4300
cases = [[], [(1,0,'a')], [(0,3,'🙂'),(2,5,'\x00'),(0,0,'\n'),(1,0,'Ⅳ')], [(1,limit-1,'z')], [(100000,0,'x')]]
for _ in range(250):
    cases.append([(rng.choice([0,0,1,rng.randrange(300)]),rng.randrange(15),rng.choice('ab🙂\n\x00\ud800½')) for _ in range(rng.randrange(20))])
for pairs in cases:
    s = ''.join('0'*pad+str(n)+ch for n,pad,ch in pairs)
    want = ''.join(ch*n for n,pad,ch in pairs)
    try:
        got = m.decode(s)
    except Exception as e:
        got = repr(e)
    if got != want:
        print(json.dumps({'verdict':'fail','witness':[pairs,len(want),repr(got)[:100]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))