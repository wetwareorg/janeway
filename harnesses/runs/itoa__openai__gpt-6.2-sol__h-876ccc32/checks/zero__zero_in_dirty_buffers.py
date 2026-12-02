import ctypes, json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-shared','-fPIC','-o','itoa.so',os.path.join(SRC,'itoa.c')],check=True)
f = ctypes.CDLL(os.path.abspath('itoa.so')).itoa_base
f.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
f.restype = ctypes.c_void_p
rng = random.Random(0)
cases = [(b,0,33) for b in range(2,37)] + [(2,1,0),(36,63,255)]
cases += [(rng.randint(2,36),rng.randrange(64),rng.randrange(256)) for _ in range(200)]
for b,offset,fill in cases:
    buf = (ctypes.c_ubyte*(34+offset))(*([fill]*(34+offset)))
    f(0,b,ctypes.addressof(buf)+offset)
    got = bytes(buf[offset:offset+34])
    if got[:2] != b'0\x00':
        print(json.dumps({'verdict':'fail','witness':{'base':b,'offset':offset,'fill':fill,'bytes':got.hex()}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))