import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
want=b"usage: itoa BASE N...\n"
tried=[]
for args in [[],["10"],[""],["36"]]:
    p=subprocess.run(["./prog"]+args,capture_output=True)
    tried.append(args)
    if p.returncode!=2 or p.stderr!=want or p.stdout!=b"":
        print(json.dumps({"verdict":"fail","witness":{"args":args,"code":p.returncode,"stdout":p.stdout.decode(),"stderr":p.stderr.decode()}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(tried)}}))
