import ctypes as C, os, pathlib, subprocess, json
src=pathlib.Path(os.environ['JANEWAY_SRC'])/'itoa.c'
subprocess.run(['gcc','-O2','-shared','-fPIC',str(src),'-o','probe.so'],check=True)
f=C.CDLL(str(pathlib.Path('probe.so').resolve())).itoa_base
f.argtypes=[C.c_int,C.c_int,C.c_void_p]; f.restype=C.c_void_p
count=0
for b in range(2,37):
    for n in (0,1,-1,35,-36,2147483647,-2147483647):
        for off in (0,1,7,31):
            buf=C.create_string_buffer(128); addr=C.addressof(buf)+off
            got=f(n,b,addr); count+=1
            if got!=addr:
                print(json.dumps({'verdict':'fail','witness':{'n':n,'base':b,'offset':off,'returned_delta':None if got is None else got-addr}})); raise SystemExit
print(json.dumps({'verdict':'pass','witness':{'cases':count}}))