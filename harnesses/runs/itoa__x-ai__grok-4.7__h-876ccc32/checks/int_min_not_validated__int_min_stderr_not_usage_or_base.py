import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"itoa.c")],check=True)
bad={b"itoa: base must be 2..36\n",b"usage: itoa BASE N...\n"}
rng=random.Random(0)
bases=list(range(2,37))
for _ in range(200):
    bases.append(rng.randint(2,36))
for b in bases:
    p=subprocess.run(["./prog",str(b),"-2147483648"],capture_output=True)
    if p.stderr in bad:
        print(json.dumps({"verdict":"fail","witness":{"base":b,"code":p.returncode,"stderr":p.stderr.decode()}}))
        break
else:
    print(json.dumps({"verdict":"pass","witness":{"tried":len(bases)}}))
