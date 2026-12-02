import json, os, random, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
values = [None,False,True,-2**31,2**31-1,'雪💥','',[],{},[1],{'call':1}]
cases = [{}]+[{'slice':v} for v in values]+[{'__proto__':{'slice':[]}}, {'length':0,'0':[1,2]}]
for _ in range(200):
    key = ''.join(rng.choices('abc雪💥',k=rng.randrange(16)))
    cases.append({key:rng.choice(values),'slice':rng.choice(values)})
for obj in cases:
    arg = json.dumps(obj,ensure_ascii=False)
    r = subprocess.run(['node',str(p),arg],capture_output=True,timeout=3)
    if r.returncode != 1 or r.stdout or b'TypeError: intervals.slice is not a function' not in r.stderr:
        print(json.dumps({'verdict':'fail','witness':{'object':obj,'status':r.returncode,'stdout':repr(r.stdout[:100]),'stderr':repr(r.stderr[:300])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))