import ctypes, json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-shared','-fPIC','-o','itoa.so',os.path.join(SRC,'itoa.c')],check=True)
f = ctypes.CDLL(os.path.abspath('itoa.so')).itoa_base
f.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
f.restype = ctypes.c_void_p
rng = random.Random(0)
hi = 2**31-1
cases = [(n,b,o) for n in [-hi,-1,0,1,hi] for b in [2,36] for o in [0,1,63]]
cases += [(n,b,3) for n in [-35,0,35] for b in [37,hi]]
cases += [(rng.randint(-hi,hi),rng.randint(2,36),rng.randrange(64)) for _ in range(200)]
for n,b,o in cases:
    buf = ctypes.create_string_buffer(34+o)
    addr = ctypes.addressof(buf)+o
    got = f(n,b,addr)
    if got != addr:
        print(json.dumps({'verdict':'fail','witness':{'n':n,'base':b,'offset':o,'returned_null':got is None,'pointer_delta':None if got is None else got-addr}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))