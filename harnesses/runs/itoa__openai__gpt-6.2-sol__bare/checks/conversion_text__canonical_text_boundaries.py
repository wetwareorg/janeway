import ctypes as C, os, pathlib, subprocess, json, random
src=pathlib.Path(os.environ['JANEWAY_SRC'])/'itoa.c'
subprocess.run(['gcc','-O2','-shared','-fPIC',str(src),'-o','probe.so'],check=True)
f=C.CDLL(str(pathlib.Path('probe.so').resolve())).itoa_base
f.argtypes=[C.c_int,C.c_int,C.c_void_p]; f.restype=C.c_void_p
limit=(1<<(8*C.sizeof(C.c_int)-1))-1
rng=random.Random(1701); count=0
for base in range(2,37):
    values={0,1,-1,limit,-limit}; power=1
    while power<=limit:
        for x in (power-1,power,power+1):
            if x<=limit: values.update((x,-x))
        power*=base
    values.update(rng.randint(-limit,limit) for _ in range(1000))
    for n in sorted(values):
        x=abs(n); digits=[]
        while x:
            x,r=divmod(x,base); digits.append('0123456789abcdefghijklmnopqrstuvwxyz'[r])
        expected=(('-' if n<0 else '')+(''.join(reversed(digits)) or '0')).encode()+b'\0'
        buf=C.create_string_buffer(b'\xa5'*96); f(n,base,C.addressof(buf)); count+=1
        got=buf.raw[:len(expected)]
        if got!=expected:
            print(json.dumps({'verdict':'fail','witness':{'n':n,'base':base,'expected':expected.hex(),'got':got.hex()}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':count}}))