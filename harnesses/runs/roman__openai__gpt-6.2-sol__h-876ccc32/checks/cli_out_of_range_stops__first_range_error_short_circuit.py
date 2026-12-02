import json, os, pathlib, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC) / 'roman.py'
compile(script.read_bytes(), str(script), 'exec')
rng = random.Random(0)
firsts = ['0','00000','٠','４０００','4000',str(2**31-1),'9'*500]
firsts += [str(rng.randint(4000,10**30)) for _ in range(200)]
tails = [[],['1'],['MCMXCIV','2'],['?'],['²'],['','I']]
expected = b'ValueError: roman numerals cover 1..3999'
for i, first in enumerate(firsts):
    args = [first,*tails[i%len(tails)]]
    p = subprocess.run([sys.executable,str(script),*args],capture_output=True,timeout=5)
    last = (p.stderr.splitlines() or [b''])[-1]
    if (p.stdout,p.returncode,last) != (b'',1,expected):
        print(json.dumps({'verdict':'fail','witness':{'first':first[:40],'first_length':len(first),'later':args[1:],'status':p.returncode,'stdout':repr(p.stdout[:100]),'last':repr(last[:140])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(firsts)}))