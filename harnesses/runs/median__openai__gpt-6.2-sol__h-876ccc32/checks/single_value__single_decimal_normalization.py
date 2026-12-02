import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [(b'-2147483648',-2**31),(b'+2147483647',2**31-1),(b'-0',0),(b'0x10',0),(b'+'+b'0'*65536+b'1',1),(b'2\x00 3',2),('4９ 5'.encode(),4)]
for _ in range(240):
    value = rng.randint(-2**31,2**31-1)
    sign = '-' if value < 0 else rng.choice(['','+'])
    text = rng.choice(['','\t','\r\n'])+sign+'0'*rng.randrange(30)+str(abs(value))+rng.choice(['',' ','x 9',' - 9','🙂 9'])
    cases.append((text.encode(),value))
for data,value in cases:
    p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
    if p.stdout != f'{value}\n'.encode():
        print(json.dumps({'verdict':'fail','witness':{'input':repr(data[:100]),'length':len(data),'value':value,'out':repr(p.stdout[:80])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))