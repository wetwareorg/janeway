import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
got=m.decode('10a')
ok=got=='a'*10
print(json.dumps({'verdict':'fail' if not ok else 'pass','witness':{'10a_len':len(got),'0010a_len':len(m.decode('0010a')),'100b_len':len(m.decode('100b'))}}))