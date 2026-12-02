import ctypes, json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-shared','-fPIC','-o','itoa.so',os.path.join(SRC,'itoa.c')],check=True)
f = ctypes.CDLL(os.path.abspath('itoa.so')).itoa_base
f.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
f.restype = ctypes.c_void_p
def magnitude(n,b):
    q,r = divmod(n,b)
    return (magnitude(q,b) if q else b'')+b'0123456789abcdefghijklmnopqrstuvwxyz'[r:r+1]
rng = random.Random(0)
hi = 2**31-1
cases = [(-n,b) for b in range(2,37) for n in sorted({1,hi,*[b**k+d for k in range(1,32) for d in (-1,0,1) if 0<b**k+d<=hi]})]
cases += [(-rng.randint(1,hi),rng.randint(2,36)) for _ in range(200)]
for n,b in cases:
    want = b'-'+magnitude(-n,b)+b'\x00'
    buf = ctypes.create_string_buffer(b'\xa5'*34,34)
    f(n,b,ctypes.addressof(buf))
    if buf.raw[:len(want)] != want:
        print(json.dumps({'verdict':'fail','witness':{'n':n,'base':b,'want':want.hex(),'got':buf.raw.hex()}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))