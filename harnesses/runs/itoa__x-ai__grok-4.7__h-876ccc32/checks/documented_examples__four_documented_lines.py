import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
want=[(["16","255"],"ff\n",True),(["2","5"],"101\n",False),(["10","-42"],"-42\n",False),(["36","35"],"z\n",False)]
for args,exp,chk in want:
    p=subprocess.run(["./prog"]+args,capture_output=True,text=True)
    if p.stdout!=exp or (chk and p.returncode!=0):
        print(json.dumps({"verdict":"fail","witness":{"args":args,"out":p.stdout,"code":p.returncode,"exp":exp}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":4}}))
