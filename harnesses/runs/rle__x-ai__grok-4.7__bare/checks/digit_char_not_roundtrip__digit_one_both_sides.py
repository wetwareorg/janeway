import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
e,d=m.encode('1'), m.decode('11')
ok=e=='11' and d==''
print(json.dumps({'verdict':'fail' if not ok else 'pass','witness':{'encode_1':e,'decode_11':d}}))