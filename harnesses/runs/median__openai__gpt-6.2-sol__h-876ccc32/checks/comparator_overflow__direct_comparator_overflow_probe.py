import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
source = os.path.join(SRC,'median.c')
with open('probe.c','w') as f:
    f.write('#define main median_main\n#include '+json.dumps(source)+'\n#undef main\nint main(void) { int a,b; if (scanf("%d%d",&a,&b)!=2) return 2; printf("%d\\n",cmp(&a,&b)); return 0; }\n')
subprocess.run(['gcc','-O2','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all','-o','probe','probe.c'],check=True)
lo,hi = -2**31,2**31-1
rng = random.Random(0)
cases = [(lo,hi),(hi,lo),(lo,1),(hi,-1),(0,lo),(1,lo)]
while len(cases) < 246:
    a,b = rng.randint(lo,hi),rng.randint(lo,hi)
    if not lo <= a-b <= hi:
        cases.append((a,b))
for a,b in cases:
    p = subprocess.run(['./probe'],input=f'{a} {b}'.encode(),capture_output=True,timeout=2)
    if p.returncode == 0 or b'signed integer overflow' not in p.stderr:
        print(json.dumps({'verdict':'fail','witness':{'a':a,'b':b,'difference':a-b,'status':p.returncode,'err':repr(p.stderr[:160])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))