import json, os, pathlib, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC) / 'roman.py'
compile(script.read_bytes(), str(script), 'exec')
rng = random.Random(0)
places = ['', 'I II III IV V VI VII VIII IX','X XX XXX XL L LX LXX LXXX XC','C CC CCC CD D DC DCC DCCC CM']
tables = [['']+p.split() for p in places]
values = dict(zip('IVXLCDM',(1,5,10,50,100,500,1000)))
def oracle(arg):
    if arg.isdigit():
        n = int(arg)
        return 'M'*(n//1000)+''.join(tables[k+1][n//10**k%10] for k in (2,1,0))
    v = [values[c] for c in arg.upper()]
    return str(sum(v)-2*sum(a for a,b in zip(v,v[1:]) if a<b))
pool = ['', 'i', 'IIV', 'MCMXCIV','0001','3999','٣٩٩٩','１','٠٠٢']
pool += [str(rng.randint(1,3999)) if rng.randrange(2) else ''.join(rng.choices('IVXLCDMivxlcdm',k=rng.randrange(30))) for _ in range(220)]
cases = [[],[''],['１'],pool[:9]] + [pool[i:i+11] for i in range(9,len(pool),11)]
for args in cases:
    want = ''.join(oracle(a)+'\n' for a in args).encode('ascii')
    p = subprocess.run([sys.executable,str(script),*args],capture_output=True,timeout=5)
    if (p.returncode,p.stdout,p.stderr) != (0,want,b''):
        print(json.dumps({'verdict':'fail','witness':{'args':args,'status':p.returncode,'stdout':repr(p.stdout[:140]),'expected':repr(want[:140]),'stderr':repr(p.stderr[-140:])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':sum(map(len,cases))}))