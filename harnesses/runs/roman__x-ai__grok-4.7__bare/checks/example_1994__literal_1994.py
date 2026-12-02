import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'roman.py')
s=importlib.util.spec_from_file_location('roman',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
a=m.to_roman(1994); b=m.from_roman('MCMXCIV')
ok=a=='MCMXCIV' and b==1994
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':{'to':a,'from':b}}))