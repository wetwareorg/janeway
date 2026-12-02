import importlib.util, os, json
p=os.path.join(os.environ['JANEWAY_SRC'],'rle.py')
s=importlib.util.spec_from_file_location('rle',p)
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
got=m.decode('2a3')
print(json.dumps({'verdict':'fail' if got!='aa' else 'pass','witness':{'2a3':got,'2a30':m.decode('2a30'),'3':m.decode('3')}}))