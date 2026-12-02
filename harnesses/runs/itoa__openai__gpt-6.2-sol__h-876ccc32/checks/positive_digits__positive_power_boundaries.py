import ctypes, json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-shared','-fPIC','-o','itoa.so',os.path.join(SRC,'itoa.c')],check=True)
f = ctypes.CDLL(os.path.abspath('itoa.so')).itoa_base
f.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
f.restype = ctypes.c_void_p
rng = random.Random(0)
hi = 2**31-1
cases = [(n,b) for b in range(2,37) for n in {1,b-1,b,b+1,hi,*[b**k+d for k in range(1,32) for d in (-1,0,1) if 0<b**k+d<=hi]}]
cases += [(rng.randint(1,hi),rng.randint(2,36)) for _ in range(200)]
for n,b in cases:
    p,r,want = 1,n,bytearray()
    while p*b <= n: p *= b
    while p:
        d = 0
        while r >= p: r -= p; d += 1
        want.append(b'0123456789abcdefghijklmnopqrstuvwxyz'[d])
        p //= b
    buf = ctypes.create_string_buffer(b'\xff'*34,34)
    f(n,b,ctypes.addressof(buf))
    if buf.raw[:len(want)+1] != want+b'\x00':
        print(json.dumps({'verdict':'fail','witness':{'n':n,'base':b,'want':want.decode(),'got':buf.raw.hex()}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))