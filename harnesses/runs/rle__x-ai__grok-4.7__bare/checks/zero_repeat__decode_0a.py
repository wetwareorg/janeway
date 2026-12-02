import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
got=m.decode('0a')
print(json.dumps({'verdict':'fail' if got!='' else 'pass','witness':{'0a':got,'00a':m.decode('00a'),'0a1b':m.decode('0a1b')}}))