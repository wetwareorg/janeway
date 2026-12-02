import ctypes as C, os, pathlib, subprocess, json
src=pathlib.Path(os.environ['JANEWAY_SRC'])/'itoa.c'
subprocess.run(['gcc','-O2','-shared','-fPIC',str(src),'-o','probe.so'],check=True)
f=C.CDLL(str(pathlib.Path('probe.so').resolve())).itoa_base
f.argtypes=[C.c_int,C.c_int,C.c_void_p]; f.restype=C.c_void_p
for base in range(2,37):
    buf=C.create_string_buffer(b'\xff'*34); f(0,base,C.addressof(buf))
    if buf.raw[:2]!=b'0\0':
        print(json.dumps({'verdict':'fail','witness':{'base':base,'first_bytes':buf.raw[:8].hex()}})); break
else:
    print(json.dumps({'verdict':'pass','witness':{'bases':35}}))